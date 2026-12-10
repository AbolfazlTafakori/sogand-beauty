import 'dotenv/config';
import { prisma } from '../src/lib/prisma.js';
import { hashSecret } from '../src/lib/auth.js';

async function main() {
  const [, , usernameArg, newPasswordArg] = process.argv;
  if (!usernameArg || !newPasswordArg) {
    console.error('Usage: tsx scripts/reset-admin-password.ts <username_or_staffCode> <new_password>');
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
