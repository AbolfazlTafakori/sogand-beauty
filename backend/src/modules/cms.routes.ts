import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { requirePermission } from '../lib/rbac.js';

const blogCreateSchema = z.object({
  slug: z.string().min(2).max(150),
  title: z.string().min(3),
  category: z.string().min(2),
  author: z.string().min(2),
  readTime: z.string().default('۵ دقیقه مطالعه'),
  excerpt: z.string().min(5),
  bodyMarkdown: z.string().min(5),
  coverUrl: z.string().optional().nullable(),
  metaTitle: z.string().optional().nullable(),
  metaKeywords: z.string().optional().nullable(),
  metaDescription: z.string().optional().nullable(),
  status: z.enum(['DRAFT', 'PUBLISHED']).default('PUBLISHED')
});

const commentCreateSchema = z.object({
  authorName: z.string().min(2),
  contact: z.string().min(3),
  content: z.string().min(3).max(1500)
});

const galleryCreateSchema = z.object({
  title: z.string().min(2),
  category: z.string().min(2),
  durationLabel: z.string().default('۳ ساعت'),
  masterName: z.string().min(2),
  beforeLabel: z.string().min(1),
  beforeDesc: z.string().min(1),
  afterLabel: z.string().min(1),
  afterDesc: z.string().min(1),
  beforeImageUrl: z.string().optional().nullable(),
  afterImageUrl: z.string().optional().nullable(),
  damageLevel: z.string().min(1),
  materialUsed: z.string().min(1),
  warranty: z.string().min(1),
  technicalNotes: z.string().min(1)
});

const reviewCreateSchema = z.object({
  clientName: z.string().min(2),
  clientTag: z.string().optional(),
  rating: z.number().int().min(1).max(5),
  compliments: z.array(z.string()).optional(),
  content: z.string().min(5).max(500),
  consentPublic: z.boolean().default(true)
});

const moderateSchema = z.object({
  status: z.enum(['APPROVED', 'REJECTED', 'PENDING'])
});

export async function cmsRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/cms/config', async () => {
    const [siteConfig, blogPosts, galleryItems, approvedReviews, courses] = await Promise.all([
      prisma.siteConfig.findUnique({ where: { id: 'main' } }),
      prisma.blogPost.findMany({ where: { status: 'PUBLISHED' }, orderBy: { createdAt: 'desc' } }),
      prisma.galleryItem.findMany({ orderBy: { createdAt: 'desc' } }),
      prisma.review.findMany({ where: { status: 'APPROVED' }, orderBy: { createdAt: 'desc' } }),
      prisma.course.findMany({ orderBy: { createdAt: 'asc' } })
    ]);

    const baseConfig = (siteConfig?.config as Record<string, unknown>) || {};
    const academyMeta = (baseConfig.academyMeta as Record<string, unknown>) || {};

    return {
      ok: true,
      data: {
        ...baseConfig,
        academy: {
          ...academyMeta,
          courses
        },
        blogPosts,
        galleryItems,
        reviews: approvedReviews
      }
    };
  });

  app.put('/api/v1/cms/config', { preHandler: [requirePermission('cms')] }, async (request) => {
    const body = z.record(z.unknown()).parse(request.body);
    const existing = await prisma.siteConfig.findUnique({ where: { id: 'main' } });
    const merged = { ...((existing?.config as Record<string, unknown>) || {}), ...body };

    const updated = await prisma.siteConfig.upsert({
      where: { id: 'main' },
      update: { config: merged as any },
      create: { id: 'main', config: merged as any }
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: 'به‌روزرسانی تنظیمات مرکزی سایت و متون عمومی (CMS)',
        target: 'SITE_CONFIG',
        ipAddress: request.ip
      }
    });

    return { ok: true, data: updated.config };
  });

  app.get('/api/v1/cms/blog', async (request) => {
    const q = z.object({
      category: z.string().optional(),
      includeDrafts: z.string().optional()
    }).parse(request.query);

    const where: Record<string, unknown> = {};
    if (q.category && q.category !== 'all') where.category = q.category;
    if (q.includeDrafts !== 'true') where.status = 'PUBLISHED';

    const posts = await prisma.blogPost.findMany({ where, orderBy: { createdAt: 'desc' } });
    return { ok: true, data: posts };
  });

  app.get('/api/v1/cms/blog/:slug', async (request) => {
    const { slug } = z.object({ slug: z.string() }).parse(request.params);
    const post = await prisma.blogPost.findUnique({
      where: { slug },
      include: {
        comments: {
          where: { status: 'APPROVED' },
          orderBy: { createdAt: 'desc' }
        }
      }
    });
    if (!post) throw new AppError(404, 'BLOG_POST_NOT_FOUND', 'مقاله مورد نظر یافت نشد.');

    await prisma.blogPost.update({
      where: { id: post.id },
      data: { viewsCount: { increment: 1 } }
    });

    return { ok: true, data: post };
  });

  app.post('/api/v1/cms/blog/:slug/comments', async (request, reply) => {
    const { slug } = z.object({ slug: z.string() }).parse(request.params);
    const body = commentCreateSchema.parse(request.body);

    const post = await prisma.blogPost.findUnique({ where: { slug } });
    if (!post) throw new AppError(404, 'BLOG_POST_NOT_FOUND', 'مقاله مورد نظر یافت نشد.');

    const comment = await prisma.blogComment.create({
      data: {
        postId: post.id,
        authorName: body.authorName,
        contact: body.contact,
        content: body.content,
        status: 'PENDING'
      }
    });

    return reply.status(201).send({ ok: true, data: comment });
  });

  app.post('/api/v1/cms/blog', { preHandler: [requirePermission('cms')] }, async (request, reply) => {
    const body = blogCreateSchema.parse(request.body);
    const post = await prisma.blogPost.create({
      data: {
        ...body,
        publishedAt: body.status === 'PUBLISHED' ? new Date() : null
      }
    });
    return reply.status(201).send({ ok: true, data: post });
  });

  app.put('/api/v1/cms/blog/:id', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = blogCreateSchema.partial().parse(request.body);
    const post = await prisma.blogPost.update({
      where: { id },
      data: {
        ...body,
        ...(body.status === 'PUBLISHED' ? { publishedAt: new Date() } : {})
      }
    });
    return { ok: true, data: post };
  });

  app.delete('/api/v1/cms/blog/:id', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.blogPost.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });

  app.get('/api/v1/cms/gallery', async (request) => {
    const { category } = z.object({ category: z.string().optional() }).parse(request.query);
    const items = await prisma.galleryItem.findMany({
      where: category && category !== 'all' ? { category } : undefined,
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: items };
  });

  app.post('/api/v1/cms/gallery', { preHandler: [requirePermission('cms')] }, async (request, reply) => {
    const body = galleryCreateSchema.parse(request.body);
    const item = await prisma.galleryItem.create({ data: body });
    return reply.status(201).send({ ok: true, data: item });
  });

  app.put('/api/v1/cms/gallery/:id', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = galleryCreateSchema.partial().parse(request.body);
    const item = await prisma.galleryItem.update({ where: { id }, data: body });
    return { ok: true, data: item };
  });

  app.delete('/api/v1/cms/gallery/:id', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.galleryItem.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });

  app.get('/api/v1/cms/reviews', async () => {
    const reviews = await prisma.review.findMany({
      where: { status: 'APPROVED' },
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: reviews };
  });

  app.post('/api/v1/cms/reviews', async (request, reply) => {
    const body = reviewCreateSchema.parse(request.body);
    const review = await prisma.review.create({
      data: {
        clientName: body.clientName,
        clientTag: body.clientTag || 'کلاینت ثبت‌شده',
        rating: body.rating,
        compliments: body.compliments || [],
        content: body.content,
        consentPublic: body.consentPublic,
        status: 'PENDING'
      }
    });
    return reply.status(201).send({ ok: true, data: review });
  });

  app.get('/api/v1/cms/reviews/all', { preHandler: [requirePermission('cms')] }, async () => {
    const reviews = await prisma.review.findMany({ orderBy: { createdAt: 'desc' } });
    const pendingCount = reviews.filter((r) => r.status === 'PENDING').length;
    return { ok: true, data: { reviews, pendingCount } };
  });

  app.patch('/api/v1/cms/reviews/:id/moderate', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const { status } = moderateSchema.parse(request.body);

    const updated = await prisma.review.update({
      where: { id },
      data: { status }
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: `تغییر وضعیت دیدگاه «${updated.clientName}» به ${status}`,
        target: `REVIEW:${updated.id}`,
        ipAddress: request.ip
      }
    });

    return { ok: true, data: updated };
  });
}
