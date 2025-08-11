# Security Guidelines

## Protecting Your Credentials

This project requires API keys and sensitive credentials. Follow these guidelines to keep them secure:

### ⚠️ NEVER commit these files:
- `.env` (contains actual secrets)
- `.streamlit/secrets.toml` (contains actual secrets)
- `config.py` (if you create it with actual keys)
- Any files containing actual API keys

### ✅ Safe to commit:
- `.env.example` (template only)
- `.streamlit/secrets.toml.example` (template only)
- `config.example.py` (template only)
- `.gitignore` (protects sensitive files)

## Setting Up Credentials

### For Local Development:
1. Copy `.env.example` to `.env`
2. Add your actual OpenAI API key to `.env`
3. Never commit the `.env` file

### For Streamlit Cloud Deployment:
1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
2. Add your actual API key to the secrets file
3. Never commit the `secrets.toml` file

### For Replit Deployment:
Use the Replit Secrets feature:
1. Go to the "Secrets" tab in your Replit
2. Add `OPENAI_API_KEY` with your actual key
3. The app will automatically use environment variables

## API Key Security Best Practices

### OpenAI API Keys:
- Keep your API key private and secure
- Don't share it in chat, email, or public forums
- Monitor your usage on the OpenAI dashboard
- Set usage limits to prevent unexpected charges
- Rotate keys regularly for maximum security

### If Your Key is Compromised:
1. Immediately revoke the compromised key in OpenAI dashboard
2. Generate a new API key
3. Update your environment variables/secrets
4. Monitor your usage for any unauthorized activity

## Environment Variables

The application looks for these environment variables:
- `OPENAI_API_KEY` (required) - Your OpenAI API key
- `OPENAI_ORG_ID` (optional) - Your OpenAI organization ID
- `ENVIRONMENT` (optional) - Set to "production" for live deployments

## File Permissions

Ensure sensitive files have proper permissions:
```bash
chmod 600 .env
chmod 600 .streamlit/secrets.toml
```

## Deployment Security

### For Production Deployments:
- Use environment variables instead of files when possible
- Enable HTTPS/TLS for all connections
- Set `STREAMLIT_SERVER_HEADLESS=true`
- Configure proper firewall rules
- Regular security updates for dependencies

## Reporting Security Issues

If you discover a security vulnerability, please:
1. Do NOT create a public GitHub issue
2. Contact the maintainers privately
3. Provide details about the vulnerability
4. Allow time for the issue to be addressed before public disclosure

---

**Remember**: Security is everyone's responsibility. Always err on the side of caution when handling sensitive credentials.