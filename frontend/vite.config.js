import { resolve } from 'path';
import { defineConfig } from 'vite';

export default defineConfig({
  root: '.',
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        services: resolve(__dirname, 'services.html'),
        serviceDetail: resolve(__dirname, 'service-detail.html'),
        booking: resolve(__dirname, 'booking.html'),
        shop: resolve(__dirname, 'shop.html'),
        shopHomecare: resolve(__dirname, 'shop-homecare.html'),
        productDetail: resolve(__dirname, 'product-detail.html'),
        cart: resolve(__dirname, 'cart.html'),
        hairQuiz: resolve(__dirname, 'hair-quiz.html'),
        therapyCompare: resolve(__dirname, 'therapy-compare.html'),
        bridalPackages: resolve(__dirname, 'bridal-packages.html'),
        vipClub: resolve(__dirname, 'vip-club.html'),
        reviewRewards: resolve(__dirname, 'review-rewards.html'),
        academyPlayer: resolve(__dirname, 'academy-player.html'),
        workshopBooking: resolve(__dirname, 'workshop-booking.html'),
        academyExam: resolve(__dirname, 'academy-exam.html'),
        careersModels: resolve(__dirname, 'careers-models.html'),
        pwaInstall: resolve(__dirname, 'pwa-install.html'),
        adminReception: resolve(__dirname, 'admin-reception.html'),
        adminCalendar: resolve(__dirname, 'admin-calendar.html'),
        staffShifts: resolve(__dirname, 'staff-shifts.html'),
        staffPortal: resolve(__dirname, 'staff-portal.html'),
        clientCrm: resolve(__dirname, 'client-crm.html'),
        posCashier: resolve(__dirname, 'pos-cashier.html'),
        staffCommission: resolve(__dirname, 'staff-commission.html'),
        inventory: resolve(__dirname, 'inventory.html'),
        inventoryAdvanced: resolve(__dirname, 'inventory-advanced.html')
      }
    }
  },
  server: {
    port: 3000,
    open: true
  }
});
