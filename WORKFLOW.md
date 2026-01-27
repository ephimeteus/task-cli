# IA-Aware Development Workflow

This document describes the workflow used to develop this project with AI assistance.

## Workflow Principles

### 1. Incremental Development
- Build one feature at a time
- Each feature should be complete and tested before moving to the next
- Don't try to build everything in one session

### 2. Feature Branch Strategy
```bash
# Create feature branch
git checkout -b feature/feature-name

# Work on feature with multiple commits
git add .
git commit -m "Descriptive message"

# Merge back to main when complete
git checkout main
git merge feature/feature-name
```

### 3. Commit Strategy
**DO:**
- Commit after each working feature
- Write descriptive commit messages
- Test before committing
- Use `git diff` to review changes

**DON'T:**
- Commit broken code
- Use vague messages like "updated" or "changes"
- Commit without testing
- Commit large batches of unrelated changes

### 4. Testing Workflow
For each feature:
1. AI suggests implementation
2. Human reviews the code
3. Human implements the changes
4. Test manually with various inputs
5. Test edge cases (invalid input, missing args, etc.)
6. Review with `git diff`
7. Commit if working

### 5. AI Assistance Guidelines

**When working with AI:**
- Review all AI-generated code before using it
- Test AI suggestions before committing
- Ask AI to explain unclear code
- Use AI for boilerplate, but understand what it does
- Don't blindly trust AI output

**Red flags to watch for:**
- Security vulnerabilities (hard-coded credentials, SQL injection, etc.)
- Missing error handling
- Overly complex solutions
- Code that doesn't match project style
- Deprecated or outdated approaches

## This Project's Timeline

### Session 1: Foundation
```
Commit 1: Initial project setup with skeleton CLI
- Created project structure
- Added .gitignore, README, skeleton code
- Established basic CLI interface
```

### Session 2: Feature Development
```
Branch: feature/add-task

Commit 2: Add task creation functionality with JSON persistence
- Implemented add_task() function
- Added JSON storage (load_tasks, save_tasks)
- Tasks stored with ID, description, completed status, timestamp

Commit 3: Add list tasks functionality
- Implemented list_tasks() function
- Display tasks with completion status
- Handle empty task list

Commit 4: Add complete task functionality
- Implemented complete_task() function
- Task ID validation
- Error handling for non-existent tasks

Commit 5: Add delete task functionality
- Implemented delete_task() function
- Re-indexing after deletion
- Error handling

Merged feature/add-task → main
```

### Session 3: Documentation
```
Commit 6: Update README with completed features
Commit 7: Add workflow documentation
```

## Git Commands Reference

### Daily Workflow
```bash
# Check status
git status

# Review changes before committing
git diff

# Stage and commit
git add <file>
git commit -m "Descriptive message"

# View history
git log --oneline

# Create feature branch
git checkout -b feature/name

# Switch branches
git checkout main

# Merge feature to main
git merge feature/name
```

### Useful Commands
```bash
# Undo uncommitted changes
git checkout -- <file>

# View what changed in last commit
git show

# View specific commit
git show <commit-hash>

# See branch structure
git log --graph --oneline --all
```

## Lessons Learned

### What Worked Well
✅ Small, focused commits made it easy to track progress
✅ Testing before committing caught issues early
✅ Feature branch kept main stable
✅ Clear commit messages make history readable
✅ AI assistance sped up boilerplate code

### What to Improve
- Could add automated tests (unit tests)
- Could use more descriptive variable names in some places
- Could add more error handling edge cases
- Could implement a proper CLI framework (argparse, click)

## Next Steps for Scaling This Workflow

### For Larger Projects
1. **Add automated testing**
   - Unit tests for each function
   - Integration tests for workflows
   - Run tests before each commit

2. **Use pull requests**
   - Even solo, review your own PRs
   - Document why changes were made
   - Use PR templates

3. **Add CI/CD**
   - Automated testing on push
   - Linting and code formatting
   - Build verification

4. **Expand .gitignore**
   - IDE-specific files
   - OS-specific files
   - Sensitive data

5. **Code review checklist**
   - Security review
   - Performance review
   - Style consistency
   - Documentation updates

### For Team Collaboration
- Establish commit message conventions
- Use branch naming conventions
- Define merge strategies
- Set up code review process
- Document AI usage in commits if relevant

## Resources
- [Git Documentation](https://git-scm.com/doc)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)