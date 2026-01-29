# NeuroShield Frontend

AI-powered malware detection platform built with Next.js 14.

## 🚀 Quick Start

### Development
```bash
npm install
npm run dev
```

Visit: http://localhost:9002

### Production Build
```bash
npm run build
npm start
```

## 📦 Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Radix UI + Shadcn
- **Animations**: Framer Motion
- **Authentication**: Firebase Auth
- **Database**: Firebase Firestore
- **AI**: Google Gemini (Genkit)

## 🔧 Configuration

### Environment Variables

Create `.env.local` for development:

```env
# Firebase
NEXT_PUBLIC_FIREBASE_API_KEY=your_key
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_domain
NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
# ... other Firebase vars

# APIs
GOOGLE_API_KEY=your_google_key
VIRUSTOTAL_API_KEY=your_vt_key
GEMINI_API_KEY=your_gemini_key

# Backend
EMBER_API_URL=http://127.0.0.1:5000

# Admin
ADMIN_GATE_PASSWORD=your_password
```

For production, use `.env.production` (already configured).

## 📁 Project Structure

```
src/
├── app/                    # Next.js app router pages
│   ├── api/               # API routes
│   ├── auth/              # Authentication pages
│   ├── admin/             # Admin dashboard
│   ├── scan/              # Scanning pages
│   └── ...
├── components/            # React components
│   ├── auth/             # Auth components
│   ├── cosmic/           # Themed UI components
│   ├── layout/           # Layout components
│   └── ui/               # Base UI components
├── contexts/             # React contexts
├── lib/                  # Utilities
├── hooks/                # Custom hooks
└── ai/                   # AI flows (Genkit)
```

## 🎨 Features

- **File Scanning**: Upload PE files for malware analysis
- **URL Scanning**: Check URLs for phishing/malicious content
- **Threat Trends**: AI-powered threat intelligence
- **Report Generation**: Automatic PDF/DOCX reports
- **Admin Dashboard**: User management and system monitoring
- **Email Verification**: Required for all users
- **Cosmic Theme**: Futuristic UI with 3D effects

## 🔐 Security

- Email verification required
- Role-based access control
- Admin gate with password protection
- Rate limiting on sensitive endpoints
- Firestore security rules

## 📱 Responsive Design

- Mobile-first approach
- Bottom navigation for mobile
- Sidebar for desktop
- Optimized for all screen sizes

## 🚀 Deployment

See `../QUICK_DEPLOY.md` for deployment instructions.

### Deploy to Vercel

1. Push to GitHub
2. Import project in Vercel
3. Set root directory: `Neuroshield`
4. Add environment variables
5. Deploy!

## 🧪 Testing

```bash
# Run development server
npm run dev

# Build for production
npm run build

# Start production server
npm start
```

## 📚 Documentation

- [Next.js Docs](https://nextjs.org/docs)
- [Firebase Docs](https://firebase.google.com/docs)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Radix UI](https://www.radix-ui.com/)

## 🆘 Support

Issues? Check:
1. Environment variables are set correctly
2. Backend API is running
3. Firebase project is configured
4. Browser console for errors

---

**Part of NeuroShield Platform** - See main README for full documentation.
