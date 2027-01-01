# Contributing Guide

This guide helps contributors set up the development environment and run tests.

Thank you for considering contributing to this project! This document outlines local development setup, testing workflows, and submission guidelines.

## Prerequisites

- **Node.js**: v18+
- **npm**: Package manager
- **Python**: 3.9+ (optional, for ML pipeline scripts in `ml/`)

## Repository Structure

- `src/`: Next.js application frontend, UI components, and API routes.
- `prisma/`: Prisma database schema (`schema.prisma`) and local SQLite DB.
- `data/`: Course catalogues, skill graphs, and resource mappings.
- `ml/`: Python machine learning pipelines, embedding models, and training scripts.
- `scripts/`: Helper scripts for data conversion and recommendation engine testing.

## Local Development Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Environment Configuration**:
   Copy `.env.example` to `.env` if provided and update environment variables:
   ```bash
   cp .env.example .env
   ```

4. **Database Setup (Prisma)**:
   Generate the Prisma client and sync schema:
   ```bash
   npx prisma generate
   npx prisma db push
   ```

5. **Start Development Server**:
   ```bash
   npm run dev
   ```

## Code Quality & Linting

Before submitting changes, check for linting or TypeScript errors:

```bash
npm run lint
npx tsc --noEmit
```

## Running Tests

### Unit & Integration Tests (Vitest)
Run unit tests with Vitest:
```bash
npm test
```

### Recommendation Engine Verification
Verify course extraction and engine matching scripts:
```bash
npx tsx scripts/test-engine.ts
```

### End-to-End Tests (Playwright)
Run Playwright E2E tests:
```bash
npx playwright test
```

### Machine Learning Scripts (Optional)
If you are working on the ML pipeline located in `ml/`:
1. Install Python dependencies:
   ```bash
   cd ml
   pip install -r requirements.txt
   ```
2. Run data collection or model scripts as described in `ml/README.md`.
3. To execute the full pipeline locally:
   ```bash
   ./ml/run.sh
   ```
4. Ensure any added Python code passes linting and unit tests.

## Commit Message Guidelines

Use conventional commits (`<type>: <short summary>`):
- `feat`: New user-facing feature or enhancement
- `fix`: Bug fix
- `docs`: Documentation updates
- `refactor`: Code change that neither fixes a bug nor adds a feature
- `test`: Adding or updating tests
- `chore`: Maintenance tasks, dependency updates, or configuration changes

Example: `feat: add RPL skill gap analysis component`

## Pull Request Process

1. Fork the repository and create a descriptive feature branch (e.g., `feat/skill-gap-ui`).
2. Ensure all linting checks and tests pass locally before opening a pull request.
3. Keep pull requests focused, concise, and include a clear description of the changes.
4. Request a review from the maintainers.
