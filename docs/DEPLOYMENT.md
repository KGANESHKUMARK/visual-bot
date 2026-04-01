# Deployment Guide

## Hugging Face Spaces Deployment

This application is optimized for deployment on Hugging Face Spaces (free tier).

### Prerequisites

- Hugging Face account
- Git installed locally
- Python 3.8+ for local testing

### Quick Deploy to Hugging Face Spaces

#### Option 1: Web Interface

1. **Create New Space**
   - Go to https://huggingface.co/spaces
   - Click "Create new Space"
   - Choose a name (e.g., `visual-qa-engine`)
   - Select SDK: **Gradio**
   - Select Hardware: **CPU basic** (free tier)
   - Set visibility (Public/Private)

2. **Upload Files**
   - Upload all project files maintaining directory structure
   - Ensure `main.py` is at root level
   - Include `requirements.txt`

3. **Configure Space**
   - Hugging Face will automatically detect Gradio app
   - Entry point: `main.py`
   - Port: 7860 (default)

4. **Build & Launch**
   - Space will automatically build
   - Monitor build logs for errors
   - Access via provided URL

#### Option 2: Git Push

1. **Clone Space Repository**
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   cd YOUR_SPACE_NAME
   ```

2. **Copy Project Files**
   ```bash
   # Copy all files maintaining structure
   cp -r /path/to/visual-bot-optimized/* .
   ```

3. **Commit & Push**
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push
   ```

4. **Monitor Build**
   - Check Space page for build status
   - Review logs for any errors

### Configuration for Hugging Face

#### Required Files

1. **`requirements.txt`** (already configured)
   ```
   gradio>=4.0.0,<5.0.0
   transformers>=4.30.0,<5.0.0
   torch>=2.0.0,<3.0.0
   Pillow>=9.0.0,<11.0.0
   python-dotenv>=1.0.0,<2.0.0
   ```

2. **`main.py`** (entry point)
   - Already configured as main entry point
   - Gradio will auto-detect and run

3. **`.gitattributes`** (optional, for LFS)
   ```
   *.pkl filter=lfs diff=lfs merge=lfs -text
   *.pt filter=lfs diff=lfs merge=lfs -text
   *.bin filter=lfs diff=lfs merge=lfs -text
   ```

#### Environment Variables (Optional)

Set in Space Settings → Variables:

```bash
VQA_MODEL_NAME=Salesforce/blip-vqa-base
VQA_DEVICE=auto
GRADIO_SERVER_NAME=0.0.0.0
GRADIO_SERVER_PORT=7860
MAX_CONCURRENT_USERS=10
```

### Free Tier Optimization

The application is optimized for Hugging Face free tier:

1. **CPU-Only Mode**
   - Automatically detects CPU/GPU
   - Works efficiently on CPU

2. **Memory Efficient**
   - Single model instance
   - In-memory session storage
   - No persistent database

3. **Lightweight Model**
   - BLIP-VQA-base (~1GB)
   - Fast loading time
   - Low memory footprint

4. **Concurrent Users**
   - Default: 10 concurrent users
   - Configurable via environment variable

### Local Testing Before Deployment

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Application**
   ```bash
   python main.py
   ```

3. **Access Locally**
   - Open browser: http://localhost:7860
   - Test all features
   - Verify functionality

4. **Test with Environment Variables**
   ```bash
   # Create .env file
   cp .env.example .env
   
   # Edit .env with your settings
   # Run with dotenv
   python -c "from dotenv import load_dotenv; load_dotenv(); from main import main; main()"
   ```

### Troubleshooting

#### Build Fails

**Issue**: Requirements installation fails
```bash
# Solution: Check requirements.txt syntax
# Ensure version constraints are valid
# Check Hugging Face build logs
```

**Issue**: Model download fails
```bash
# Solution: Verify model name in config/settings.py
# Check Hugging Face model hub availability
# Ensure internet connectivity during build
```

#### Runtime Errors

**Issue**: Port already in use
```bash
# Solution: Change GRADIO_SERVER_PORT in environment
# Default 7860 should work on Hugging Face
```

**Issue**: Out of memory
```bash
# Solution: Reduce MAX_CONCURRENT_USERS
# Use smaller model if needed
# Upgrade to paid tier for more resources
```

**Issue**: Slow response times
```bash
# Solution: Normal on CPU (free tier)
# Consider GPU upgrade for production
# Optimize MAX_ANSWER_LENGTH
```

### Monitoring & Maintenance

1. **Check Logs**
   - View in Space settings
   - Monitor for errors
   - Track usage patterns

2. **Update Dependencies**
   ```bash
   # Update requirements.txt
   # Push changes
   # Space will rebuild automatically
   ```

3. **Model Updates**
   ```bash
   # Change VQA_MODEL_NAME in settings.py
   # Or set environment variable
   # Rebuild space
   ```

### Production Deployment (Paid Tier)

For production use, consider:

1. **GPU Hardware**
   - Faster inference
   - Better user experience
   - Higher cost

2. **Persistent Storage**
   - Add database for sessions
   - Store conversation history
   - Implement user accounts

3. **Scaling**
   - Increase MAX_CONCURRENT_USERS
   - Add load balancing
   - Implement caching

4. **Monitoring**
   - Add analytics
   - Error tracking
   - Performance metrics

### Alternative Deployment Options

#### Docker Deployment

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 7860

CMD ["python", "main.py"]
```

Build and run:
```bash
docker build -t visual-qa-engine .
docker run -p 7860:7860 visual-qa-engine
```

#### Cloud Platforms

- **AWS**: Deploy on EC2 or ECS
- **Google Cloud**: Deploy on Cloud Run
- **Azure**: Deploy on App Service
- **Railway**: Direct deployment from Git
- **Render**: Web service deployment

### Security Considerations

1. **API Keys**: Use environment variables
2. **Rate Limiting**: Configure MAX_CONCURRENT_USERS
3. **Input Validation**: Already implemented
4. **HTTPS**: Enabled by default on Hugging Face

### Cost Optimization

1. **Free Tier**: Sufficient for demos and testing
2. **CPU vs GPU**: Use CPU for cost savings
3. **Auto-sleep**: Hugging Face spaces sleep when inactive
4. **Resource Limits**: Set appropriate limits

### Support & Resources

- **Hugging Face Docs**: https://huggingface.co/docs/hub/spaces
- **Gradio Docs**: https://gradio.app/docs
- **BLIP Model**: https://huggingface.co/Salesforce/blip-vqa-base
- **Issues**: Report in project repository
