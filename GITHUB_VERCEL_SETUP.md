# Setting Up GitHub Actions for Automatic Vercel Deployment

This guide will help you set up GitHub Actions to automatically deploy your project to Vercel whenever changes are pushed to the main branch.

## Step 1: Generate Vercel Tokens and IDs

1. **Log in to Vercel CLI**:
   ```bash
   npx vercel login
   ```
   Follow the prompts to complete the login process.

2. **Link your project to Vercel**:
   ```bash
   npx vercel link
   ```
   Follow the prompts to link your project. Take note of the Project ID and Org ID displayed.

3. **Get your Vercel token**:
   ```bash
   npx vercel whoami --token
   ```
   This will display your Vercel token. Copy it.

## Step 2: Add Secrets to GitHub Repository

1. Go to your GitHub repository.
2. Click on "Settings" tab.
3. In the left sidebar, click on "Secrets and variables" > "Actions".
4. Click on "New repository secret" and add the following secrets:

   - **VERCEL_TOKEN**: The token you got from `vercel whoami --token`
   - **VERCEL_PROJECT_ID**: The Project ID displayed after running `vercel link`
   - **VERCEL_ORG_ID**: The Org ID displayed after running `vercel link`

## Step 3: Verify Workflow File

The GitHub Actions workflow file should be located at `.github/workflows/deploy.yml`. It should contain:

```yaml
name: Deploy to Vercel

on:
  push:
    branches:
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
        
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          
      - name: Install dependencies
        run: npm ci
        
      - name: Install Vercel CLI
        run: npm install --global vercel@latest
        
      - name: Deploy to Vercel
        run: vercel deploy --prod --token ${{ secrets.VERCEL_TOKEN }}
        env:
          VERCEL_TOKEN: ${{ secrets.VERCEL_TOKEN }}
          VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}
          VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}
```

## Step 4: Test Automatic Deployment

1. Push a small change to your main branch
2. Go to the "Actions" tab in your GitHub repository
3. You should see the workflow running
4. Once completed, verify that your changes are deployed to your Vercel site

## Troubleshooting

If your automatic deployment is not working, check the following:

1. **Workflow Logs**: Check the GitHub Actions logs for any errors
2. **Secrets**: Ensure all secrets are correctly set up
3. **Branch Name**: Make sure you're pushing to the main branch
4. **Vercel Project**: Verify that your Vercel project exists and is correctly linked

## Additional Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Vercel CLI Documentation](https://vercel.com/docs/cli)
- [Setting up GitHub Actions secrets](https://docs.github.com/en/actions/security-guides/encrypted-secrets) 