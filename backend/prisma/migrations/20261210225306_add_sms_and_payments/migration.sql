-- CreateEnum
CREATE TYPE "PaymentProvider" AS ENUM ('ZARINPAL', 'ZIBAL', 'MOCK');

-- CreateEnum
CREATE TYPE "PaymentTargetType" AS ENUM ('ORDER', 'APPOINTMENT', 'WORKSHOP');

-- CreateEnum
CREATE TYPE "PaymentTxStatus" AS ENUM ('INITIATED', 'VERIFIED', 'FAILED', 'CANCELLED', 'EXPIRED');

-- CreateEnum
CREATE TYPE "SmsProvider" AS ENUM ('KAVENEGAR', 'SMSIR', 'CONSOLE');

-- CreateEnum
CREATE TYPE "SmsTemplateKey" AS ENUM ('OTP', 'BOOKING_CONFIRMED', 'BOOKING_CANCELLED', 'ORDER_PAID', 'ORDER_SHIPPED', 'WORKSHOP_CONFIRMED', 'TEST');

-- CreateEnum
CREATE TYPE "SmsLogStatus" AS ENUM ('SENT', 'FAILED', 'SIMULATED');

-- CreateTable
CREATE TABLE "PaymentTransaction" (
    "id" TEXT NOT NULL,
    "trackingCode" TEXT NOT NULL,
    "provider" "PaymentProvider" NOT NULL,
    "targetType" "PaymentTargetType" NOT NULL,
    "targetId" TEXT NOT NULL,
    "amountToman" INTEGER NOT NULL,
    "amountRial" BIGINT NOT NULL,
    "authority" TEXT NOT NULL,
    "status" "PaymentTxStatus" NOT NULL DEFAULT 'INITIATED',
    "refId" TEXT,
    "cardPan" TEXT,
    "gatewayCode" TEXT,
    "gatewayMessage" TEXT,
    "payerMobile" TEXT,
    "description" TEXT NOT NULL,
    "expiresAt" TIMESTAMP(3) NOT NULL,
    "verifiedAt" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "PaymentTransaction_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "SmsLog" (
    "id" TEXT NOT NULL,
    "provider" "SmsProvider" NOT NULL,
    "templateKey" "SmsTemplateKey" NOT NULL,
    "recipient" TEXT NOT NULL,
    "maskedPreview" TEXT NOT NULL,
    "status" "SmsLogStatus" NOT NULL,
    "providerMessageId" TEXT,
    "errorMessage" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "SmsLog_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "PaymentTransaction_trackingCode_key" ON "PaymentTransaction"("trackingCode");

-- CreateIndex
CREATE UNIQUE INDEX "PaymentTransaction_authority_key" ON "PaymentTransaction"("authority");

-- CreateIndex
CREATE INDEX "PaymentTransaction_targetType_targetId_idx" ON "PaymentTransaction"("targetType", "targetId");

-- CreateIndex
CREATE INDEX "PaymentTransaction_status_expiresAt_idx" ON "PaymentTransaction"("status", "expiresAt");

-- CreateIndex
CREATE INDEX "SmsLog_recipient_createdAt_idx" ON "SmsLog"("recipient", "createdAt");

-- CreateIndex
CREATE INDEX "SmsLog_templateKey_createdAt_idx" ON "SmsLog"("templateKey", "createdAt");
