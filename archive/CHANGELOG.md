# Changelog

All notable changes to this project will be documented in this file.

## [2.0.0] - 2024 - Enterprise Restructure

### Added
- **Modular Architecture**: Split monolithic `app.py` into organized modules
  - `config/`: Configuration management with environment variables
  - `core/`: Core business logic (VQA engine, session memory)
  - `services/`: Business services layer
  - `ui/`: User interface components
  - `utils/`: Utility functions
  - `docs/`: Comprehensive documentation

- **Configuration System**:
  - Environment-based configuration via `.env` files
  - Configurable model, server, and UI settings
  - Validation on startup
  - `.env.example` template

- **Documentation**:
  - Architecture guide (`docs/ARCHITECTURE.md`)
  - Deployment guide (`docs/DEPLOYMENT.md`)
  - API documentation (`docs/API.md`)
  - Enhanced README with badges and examples

- **Developer Experience**:
  - `.gitignore` for clean repository
  - Type hints throughout codebase
  - Comprehensive docstrings
  - Separation of concerns

### Changed
- **Entry Point**: New `main.py` as primary entry point
- **Code Organization**: Separated UI, business logic, and configuration
- **Dependencies**: Added version constraints in `requirements.txt`
- **README**: Complete rewrite with enterprise documentation

### Maintained
- **Functionality**: All original features preserved
- **UI/UX**: Identical user experience
- **Model**: Same BLIP-VQA-base model
- **Compatibility**: Backward compatible with Hugging Face Spaces

### Technical Improvements
- **Testability**: Modular components easier to test
- **Maintainability**: Clear separation of concerns
- **Scalability**: Easy to extend and modify
- **Configurability**: Environment-based settings
- **Documentation**: Enterprise-level docs

## [1.0.0] - Original Release

### Features
- Image-grounded question answering
- Multi-turn conversations
- Session management
- Basic and Advanced UI modes
- Topic suggestions
- BLIP-VQA integration
- Gradio interface

---

**Migration Note**: The original `app.py` is preserved for reference. New deployments should use `main.py` as the entry point.
