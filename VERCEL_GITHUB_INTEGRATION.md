# Setting Up Vercel GitHub Integration

This guide will help you set up the Vercel GitHub Integration for automatic deployments.

## Step 1: Connect Your GitHub Repository to Vercel

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click "Add New..." > "Project"
3. Select "Import Git Repository"
4. Choose your GitHub account and repository
5. If you haven't connected GitHub yet, click "Connect GitHub Account" and follow the authorization steps

## Step 2: Configure Project Settings

1. Choose your repository from the list
2. Configure the project settings:
   - **Project Name**: Choose a name or use the default
   - **Framework Preset**: Next.js
   - **Root Directory**: ./
   - **Build Command**: Override if needed or leave default
   - **Output Directory**: .next
   - **Install Command**: npm install && pip install -r requirements.txt

3. Environment Variables:
   - Click "Environment Variables"
   - Add the following:
     - `OPENAI_API_KEY`: Your OpenAI API key
     - `DEFAULT_YEAR`: 2023 (or current year)

4. Click "Deploy"

## Step 3: Enable Auto-Deployments

1. After the first deployment, go to your project in the Vercel dashboard
2. Click on "Settings" tab
3. Go to "Git" in the left sidebar
4. Under "Deployments", make sure "Production Branch" is set to "main"
5. Enable "Auto-Deploy" if it's not already enabled

## Step 4: Test the Integration

1. Make a small change to your repository
2. Commit and push to the main branch
3. Go to your Vercel dashboard
4. You should see a new deployment automatically started
5. Once completed, verify your changes on the live site

## Benefits of Vercel GitHub Integration

- **Simpler Setup**: No need for GitHub Actions workflows
- **Preview Deployments**: Get preview deployments for pull requests
- **Deployment Protection**: Add deployment protection rules
- **Integrated Analytics**: View deployment analytics in Vercel dashboard
- **Rollbacks**: Easily roll back to previous deployments

## Additional Configuration Options

### Custom Domains

1. Go to your project in Vercel dashboard
2. Click "Settings" > "Domains"
3. Add your custom domain and follow the verification steps

### Team Collaboration

1. Create a team in Vercel
2. Transfer your project to the team
3. Invite team members to collaborate

### Environment Variables

1. Go to "Settings" > "Environment Variables"
2. Add different variables for Production, Preview, and Development environments

## Need Help?

Visit [Vercel Documentation](https://vercel.com/docs) or [Vercel Support](https://vercel.com/support) for additional assistance. 