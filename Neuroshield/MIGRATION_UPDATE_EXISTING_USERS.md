# Migration: Update Existing Users with Email Verification Status

## Issue
Existing users in Firestore don't have the `emailVerified` field, so they won't appear in the admin dashboard after the filter is applied.

## Solution Options

### Option 1: Wait for Users to Log In (Automatic)
- When existing users log in, the AuthContext will automatically update their `emailVerified` status
- No manual intervention needed
- Users will appear in admin dashboard after their next login

### Option 2: Manual Migration (Immediate)
Run this script once to update all existing users in Firestore.

## Migration Script

You can run this in your browser console while logged in as admin, or create a one-time API endpoint.

### Browser Console Method:

1. Go to your app and open browser console (F12)
2. Make sure you're logged in as admin
3. Paste and run this code:

```javascript
// Migration script to update existing users
async function migrateExistingUsers() {
  const { getAuth } = await import('firebase/auth');
  const { collection, getDocs, doc, updateDoc } = await import('firebase/firestore');
  const { db } = await import('./lib/firebase');
  
  const auth = getAuth();
  const currentUser = auth.currentUser;
  
  if (!currentUser) {
    console.error('You must be logged in to run this migration');
    return;
  }
  
  try {
    const usersRef = collection(db, 'users');
    const snapshot = await getDocs(usersRef);
    
    let updated = 0;
    let skipped = 0;
    
    for (const userDoc of snapshot.docs) {
      const userData = userDoc.data();
      
      // If emailVerified field doesn't exist, set it to true (assume existing users are verified)
      if (userData.emailVerified === undefined) {
        await updateDoc(doc(db, 'users', userDoc.id), {
          emailVerified: true
        });
        updated++;
        console.log(`Updated user: ${userData.email}`);
      } else {
        skipped++;
      }
    }
    
    console.log(`Migration complete! Updated: ${updated}, Skipped: ${skipped}`);
  } catch (error) {
    console.error('Migration failed:', error);
  }
}

// Run the migration
migrateExistingUsers();
```

### Alternative: Create API Endpoint

Create a file: `src/app/api/admin/migrate-users/route.ts`

```typescript
import { NextRequest, NextResponse } from 'next/server';
import { adminAuth, adminDb } from '@/lib/firebase-admin';

export async function POST(request: NextRequest) {
  try {
    const authHeader = request.headers.get('Authorization');
    if (!authHeader?.startsWith('Bearer ')) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    const token = authHeader.split('Bearer ')[1];
    const decodedToken = await adminAuth.verifyIdToken(token);
    const callingUid = decodedToken.uid;

    // Verify admin role
    const callerDoc = await adminDb.collection('users').doc(callingUid).get();
    if (!callerDoc.exists || callerDoc.data()?.role !== 'admin') {
      return NextResponse.json({ error: 'Admin access required' }, { status: 403 });
    }

    // Get all users from Firestore
    const usersSnapshot = await adminDb.collection('users').get();
    
    let updated = 0;
    let skipped = 0;
    const batch = adminDb.batch();

    usersSnapshot.docs.forEach((doc) => {
      const userData = doc.data();
      
      // If emailVerified doesn't exist, set it to true
      if (userData.emailVerified === undefined) {
        batch.update(doc.ref, { emailVerified: true });
        updated++;
      } else {
        skipped++;
      }
    });

    await batch.commit();

    return NextResponse.json({
      success: true,
      message: `Migration complete. Updated: ${updated}, Skipped: ${skipped}`,
      data: { updated, skipped }
    });

  } catch (error: any) {
    console.error('Migration error:', error);
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

Then call it from your admin panel or using curl:

```bash
curl -X POST http://localhost:9002/api/admin/migrate-users \
  -H "Authorization: Bearer YOUR_ADMIN_TOKEN" \
  -H "Content-Type: application/json"
```

## Recommendation

**For Production:**
- Use Option 2 (Manual Migration) to immediately update all existing users
- This ensures existing users appear in the admin dashboard right away

**For Development:**
- Option 1 is fine - users will update automatically on next login

## After Migration

Once migration is complete:
- All existing users will have `emailVerified: true`
- New signups will have `emailVerified: false` until they verify
- Admin dashboard will show only verified users
