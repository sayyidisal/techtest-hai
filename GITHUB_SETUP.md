# GitHub Setup Guide

## 🚀 **Initial Setup**

### **1. Initialize Git Repository**
```bash
# Initialize git in root folder
git init

# Add all files (except those in .gitignore)
git add .

# Initial commit
git commit -m "Initial commit: LLM Maps project with geolocation features"
```

### **2. Create GitHub Repository**
1. Go to https://github.com/new
2. Name: `llm-maps-project` (or your preferred name)
3. Description: "Local LLM with Google Maps integration and geolocation features"
4. Make it **Public** or **Private** (your choice)
5. **Don't** initialize with README (we already have one)

### **3. Connect and Push**
```bash
# Add remote origin
git remote add origin https://github.com/YOUR_USERNAME/llm-maps-project.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## 🔒 **Security Checklist**

### **✅ Files Protected by .gitignore:**
- `.env` - Environment variables with API keys
- `node_modules/` - Node.js dependencies
- `__pycache__/` - Python cache files
- `.DS_Store` - macOS system files
- `build/` - React build files
- `*.log` - Log files
- `credentials.json` - Google API credentials

### **✅ Files Safe to Commit:**
- `README.md` - Project documentation
- `IMPLEMENTATION_DETAILS.md` - Technical details
- `backend/` - Python backend code
- `frontend/` - React frontend code
- `docker-compose.yml` - Docker configuration
- `.env.example` - Environment template
- `requirements.txt` - Python dependencies
- `package.json` - Node.js dependencies

## 📋 **Repository Structure**
```
llm-maps-project/
├── .gitignore              # Git ignore rules
├── .env.example           # Environment template
├── README.md              # Project documentation
├── IMPLEMENTATION_DETAILS.md
├── backend/               # Python FastAPI backend
├── frontend/              # React frontend
├── docker-compose.yml     # Docker setup
└── setup.sh              # Setup script
```

## 🔧 **Environment Setup for Contributors**

### **For New Contributors:**
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/llm-maps-project.git
cd llm-maps-project

# Copy environment template
cp .env.example .env

# Edit .env with your API keys
# Add your Google Maps API key
# Add your secret key

# Setup backend
cd backend
pip install -r requirements.txt

# Setup frontend
cd ../frontend
npm install

# Run the application
# Terminal 1: Backend
cd backend && uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend && npm start
```

## 🚨 **Important Security Notes**

### **Never Commit:**
- ❌ `.env` files
- ❌ API keys
- ❌ Secret keys
- ❌ Database credentials
- ❌ Personal information

### **Always Commit:**
- ✅ `.env.example` (template only)
- ✅ Code files
- ✅ Documentation
- ✅ Configuration templates

## 📝 **Commit Guidelines**

### **Good Commit Messages:**
```bash
git commit -m "feat: add geolocation support with auto-permission request"
git commit -m "fix: resolve Google Maps API location_bias parameter issue"
git commit -m "docs: update README with deployment instructions"
git commit -m "style: improve UI with location status indicators"
```

### **Branch Naming:**
```bash
# Feature branches
git checkout -b feature/geolocation
git checkout -b feature/google-maps-integration

# Bug fix branches
git checkout -b fix/api-error-handling
git checkout -b fix/cors-issues

# Documentation branches
git checkout -b docs/update-readme
```

## 🔄 **Workflow**

### **Development Workflow:**
```bash
# 1. Create feature branch
git checkout -b feature/new-feature

# 2. Make changes
# Edit files...

# 3. Test locally
# Run backend and frontend

# 4. Commit changes
git add .
git commit -m "feat: add new feature"

# 5. Push to GitHub
git push origin feature/new-feature

# 6. Create Pull Request on GitHub
```

## 📊 **GitHub Features to Use**

### **Issues:**
- 🐛 Bug reports
- 💡 Feature requests
- 📝 Documentation updates
- 🔧 Setup questions

### **Pull Requests:**
- ✅ Code review
- ✅ Automated testing
- ✅ Documentation updates
- ✅ Security checks

### **Actions (Optional):**
- 🔄 Automated testing
- 📦 Automated deployment
- 🔒 Security scanning
- 📊 Code coverage

## 🎯 **Next Steps**

1. **Push to GitHub** ✅
2. **Add collaborators** (if needed)
3. **Set up branch protection** (for main branch)
4. **Configure GitHub Actions** (optional)
5. **Add issue templates** (optional)
6. **Set up deployment** (Vercel, Railway, etc.)

## 🔗 **Useful Links**

- **GitHub Repository**: https://github.com/YOUR_USERNAME/llm-maps-project
- **Live Demo**: (after deployment)
- **Documentation**: README.md
- **API Docs**: http://localhost:8000/docs (local) 