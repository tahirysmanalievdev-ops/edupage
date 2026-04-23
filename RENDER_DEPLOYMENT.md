# Deploying EduPage Dashboard to Render

This guide walks you through deploying your Django EduPage Dashboard to **Render** (a free cloud hosting platform).

## Prerequisites

- A [Render account](https://render.com) (free)
- Your EduPage credentials (username, password, subdomain)
- The GitHub repository pushed to GitHub

## Step-by-Step Deployment

### Step 1: Push Your Code to GitHub

First, initialize git and push your project to GitHub:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: EduPage Dashboard"

# Add remote (replace YOUR_USERNAME and YOUR_REPO)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Push to main branch
git branch -M main
git push -u origin main
```

### Step 2: Create a Render Account & Connect GitHub

1. Go to [render.com](https://render.com)
2. Sign up (you can use GitHub account)
3. Click **"New +"** → **"Web Service"**
4. Select **"Deploy an existing repository"**
5. Connect your GitHub account and select your repository

### Step 3: Configure the Web Service

When creating the web service, Render will auto-detect your `render.yaml` file. Here's what will be set:

**Basic Settings:**
- **Name:** `edupage-dashboard` (or your preferred name)
- **Region:** Choose closest to you (e.g., `us-ohio`, `eu-frankfurt`)
- **Branch:** `main`
- **Runtime:** Python (auto-detected)
- **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
- **Start Command:** `gunicorn edupage_dashboard.wsgi:application --bind 0.0.0.0:${PORT}`

### Step 4: Set Environment Variables

On the Render dashboard, go to **"Environment"** and add these variables:

#### Required Credentials (⚠️ Keep these SECRET!)
```
EDU_USER = your_email@example.com
EDU_PASS = your_edupage_password
EDU_SUBDOMAIN = your_school_subdomain
```

#### Optional (Auto-generated or Pre-set)
```
DEBUG = False
SECRET_KEY = (Render auto-generates this)
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

#### Update ALLOWED_HOSTS
After your service is created, Render will give you a URL like `https://edupage-dashboard.onrender.com`. Update:
```
ALLOWED_HOSTS = edupage-dashboard.onrender.com
```

### Step 5: Deploy

1. Click **"Create Web Service"**
2. Render will automatically:
   - Install dependencies from `requirements.txt`
   - Run `collectstatic` for static files
   - Start the Django app with gunicorn

3. **Monitor the build:**
   - Check the **"Logs"** tab to see build progress
   - Wait for ✅ "Your service is live"

### Step 6: Access Your App

Once deployed, your app will be live at:
```
https://your-service-name.onrender.com
```

Visit it in your browser and you should see the EduPage dashboard!

---

## Troubleshooting

### ❌ Build fails with "ModuleNotFoundError"
- **Cause:** Missing dependencies
- **Solution:** Make sure all packages are in `requirements.txt`:
  ```bash
  pip freeze > requirements.txt
  ```
- Then push and redeploy

### ❌ "Invalid credentials" error on app load
- **Cause:** EDU_USER, EDU_PASS, or EDU_SUBDOMAIN not set correctly
- **Solution:** 
  1. Go to Render dashboard → Environment
  2. Double-check credentials match your EduPage account
  3. Trigger redeploy (push a commit or use Render's redeploy button)

### ❌ "DisallowedHost" error
- **Cause:** ALLOWED_HOSTS not set to your Render URL
- **Solution:**
  1. Get your actual Render URL from the service page
  2. Set `ALLOWED_HOSTS = your-actual-url.onrender.com`
  3. Redeploy

### ❌ Static files (CSS/JS) not loading
- **Cause:** `collectstatic` failed or WhiteNoise not configured
- **Solution:** Check logs and verify `settings.py` has:
  ```python
  STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
  MIDDLEWARE = [..., 'whitenoise.middleware.WhiteNoiseMiddleware', ...]
  ```

### ❌ App crashes on first load
- **Cause:** Database or authentication error
- **Solution:**
  1. Check logs for detailed error
  2. Verify environment variables
  3. Ensure EduPage API is accessible

---

## Advanced: Auto-Deploy on Push

Render automatically redeploys when you push to your main branch. To test:

1. Make a small change locally
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update"
   git push origin main
   ```
3. Watch the **"Logs"** tab on Render dashboard
4. App redeploys automatically! ✅

---

## Performance Tips

### Free Plan Limits
- Render free tier apps spin down after 15 minutes of inactivity
- First request after spin-down takes 30 seconds (cold start)
- Suitable for personal/school projects

### Upgrade to Paid (Optional)
- **Pro plan:** Always running, ~$7/month
- Better for active use or production

### Optimize Caching
Your app already caches:
- **Timetable:** 10 minutes
- **Homework:** 10 minutes
- **Grades:** 30 minutes

This reduces API calls to EduPage significantly!

---

## Security Best Practices

✅ **Already configured:**
- `DEBUG = False` on production
- `HTTPS` enforced (SECURE_SSL_REDIRECT)
- Secure cookies (SESSION_COOKIE_SECURE, CSRF_COOKIE_SECURE)
- CSRF protection enabled

✅ **Additional recommendations:**
- Never commit `.env` file to GitHub
- Use Render's Environment for secrets (not code)
- Regularly update `requirements.txt`
- Monitor logs for errors

---

## Success Checklist

- [ ] GitHub repository created and code pushed
- [ ] Render account created
- [ ] Web service created from repository
- [ ] Environment variables set (EDU_USER, EDU_PASS, EDU_SUBDOMAIN)
- [ ] ALLOWED_HOSTS updated to your Render URL
- [ ] Build completes successfully
- [ ] Service is live and accessible
- [ ] Can see dashboard at your Render URL
- [ ] Timetable/homework/grades load correctly

---

## Next Steps

1. **Add a database** (optional): Use Render's PostgreSQL for better reliability
2. **Set up monitoring**: Configure Render alerts for crashes
3. **Custom domain** (optional): Point your own domain to Render service
4. **Analytics**: Add logging/monitoring for usage tracking

---

**Questions?** Check the official docs:
- [Render Documentation](https://render.com/docs)
- [Django on Render](https://render.com/docs/deploy-django)
