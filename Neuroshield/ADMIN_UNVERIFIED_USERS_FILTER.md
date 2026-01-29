# Admin User Management - Filter Unverified Users

## Overview
Updated the admin user management page to hide users who haven't verified their email addresses, as they are not considered active users.

## Changes Made

### 1. Updated AuthContext
**File:** `src/contexts/AuthContext.tsx`

**Changes:**
- Added `emailVerified` field to Firestore user document on auth state change
- Set `emailVerified: false` when new users sign up
- Updates `emailVerified` status automatically when user verifies email

**Why:** Firebase Auth stores email verification status, but it's not in Firestore by default. We now sync it to Firestore for easy querying.

### 2. Updated Admin Users Page
**File:** `src/app/admin/users/page.tsx`

**Changes:**
- Added `emailVerified` field to `NeuroUser` interface
- Filter out users where `emailVerified === false`
- Default to `true` for existing users (backward compatibility)

**Code:**
```typescript
// Filter out unverified users
const verifiedUsers = usersWithCounts.filter(user => user.emailVerified);
```

## How It Works

### User Signup Flow
1. User signs up → `emailVerified: false` stored in Firestore
2. User verifies email → Firebase Auth updates verification status
3. User logs in → AuthContext syncs `emailVerified: true` to Firestore
4. Admin dashboard now shows the user

### Admin Dashboard
- Only displays users with `emailVerified: true`
- Unverified users are hidden from the roster
- User count reflects only verified users

## Benefits

1. **Cleaner Admin View**: Only shows actual active users
2. **Accurate Metrics**: User count reflects verified users only
3. **Better Data Quality**: Filters out incomplete signups
4. **Security**: Ensures only verified emails are considered users

## Backward Compatibility

Existing users (created before this update) will:
- Default to `emailVerified: true` (assumed verified)
- Be visible in admin dashboard
- Get proper status on next login

## Testing

To test:
1. Sign up with a new email (don't verify)
2. Check admin dashboard → User should NOT appear
3. Verify the email
4. Log in with verified account
5. Check admin dashboard → User should NOW appear

## Notes

- Unverified users still exist in Firebase Auth
- They just don't appear in the admin user management interface
- Once they verify and log in, they'll appear automatically
- This doesn't affect admin users (they should verify too)
