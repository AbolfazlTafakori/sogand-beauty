import 'dotenv/config';
import fs from 'node:fs';
import type { prisma as PrismaType } from '../src/lib/prisma.js';
import type { hashSecret as HashSecretType } from '../src/lib/auth.js';

// Resolve from src/ in dev or compiled dist/ inside minimal production containers.
const useSrc = fs.existsSync(new URL('../src/lib/prisma.ts', import.meta.url));
const [{ prisma }, { hashSecret }] = (await Promise.all([
  import(useSrc ? '../src/lib/prisma.js' : '../dist/lib/prisma.js'),
  import(useSrc ? '../src/lib/auth.js' : '../dist/lib/auth.js')
])) as [{ prisma: typeof PrismaType }, { hashSecret: typeof HashSecretType }];

async function main() {
  const [, , usernameCli, newPasswordCli] = process.argv;
  const usernameArg = (process.env.TARGET_USERNAME ?? usernameCli ?? '').trim();
  const newPasswordArg = process.env.TARGET_PASSWORD ?? newPasswordCli ?? '';
  if (!usernameArg || !newPasswordArg) {
    console.error(
      'Usage: tsx scripts/reset-admin-password.ts <username_or_staffCode> <new_password>\n' +
        '   or: TARGET_USERNAME=... TARGET_PASSWORD=... tsx scripts/reset-admin-password.ts'
    );
    process.exit(1);
  }

  if (newPasswordArg.length < 8) {
    console.error('Error: New password must be at least 8 characters long.');
    process.exit(1);
  }

  const staff = await prisma.staffAccount.findFirst({
    where: { OR: [{ username: usernameArg.trim() }, { staffCode: usernameArg.trim() }] }
  });

  if (!staff) {
    console.error(`Error: Staff account "${usernameArg}" not found.`);
    process.exit(1);
  }

  await prisma.staffAccount.update({
    where: { id: staff.id },
    data: { passwordHash: hashSecret(newPasswordArg) }
  });

  await prisma.securityAuditLog.create({
    data: {
      actorId: staff.id,
      actorName: `${staff.fullName} (CLI)`,
      action: `بازنشانی رمز عبور حساب پرسنلی (${staff.username}) از طریق اسکریپت CLI`,
      target: `STAFF:${staff.id}`
    }
  });

  console.log(`Password updated successfully for ${staff.fullName} (${staff.username}).`);
}

main()
  .catch((err) => {
    console.error(err);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
