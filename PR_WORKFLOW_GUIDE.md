# Pull Request Workflow Guide
*A condensed manual from completing the Task Manager color coding feature*

## Quick Reference: Complete PR Workflow

### 1. Initial Setup (One-Time)

```bash
# Create GitHub repository (via GitHub website)
# Then connect local project to GitHub:

git remote add origin https://github.com/USERNAME/REPO-NAME.git
git branch -M main
git push -u origin main
```

### 2. Feature Development Cycle

```bash
# Start from main
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/feature-name

# Make your code changes
# ...edit files...

# Review changes
git diff
git status

# Stage and commit
git add filename
git commit -m "Clear, descriptive message

- Detail 1
- Detail 2
- Detail 3"

# Push feature branch to GitHub
git push origin feature/feature-name
```

### 3. Create Pull Request

**On GitHub:**
1. Click the yellow banner "Compare & pull request" 
2. Fill in PR title (auto-filled from commit)
3. Write description:
   - What the PR does
   - Changes made
   - Testing done
4. Click "Create pull request"

### 4. Review Pull Request

**Files Changed Tab - Check:**
- ✅ Only intended files changed
- ✅ No debug code left behind
- ✅ No sensitive data (passwords, tokens)
- ✅ No accidental file inclusions
- ✅ Code is clean and readable

### 5. Merge Pull Request

**On GitHub:**
1. Click "Merge pull request"
2. Click "Confirm merge"
3. Click "Delete branch" (optional but recommended)

### 6. Sync Local Repository

```bash
# Switch to main
git checkout main

# Pull merged changes
git pull origin main

# Delete local feature branch (optional)
git branch -d feature/feature-name

# Verify
git log --oneline
```

---

## PR Best Practices

### Commit Messages
```
Good: "Add color coding to CLI output"
Bad:  "updates"

Good: "Fix task deletion bug when ID doesn't exist"
Bad:  "fixed stuff"
```

### PR Descriptions
Include:
- **What** - What does this PR do?
- **Why** - Why is this change needed?
- **How** - What approach did you take?
- **Testing** - How did you verify it works?

### Before Merging
- [ ] Code reviewed (even if reviewing yourself)
- [ ] Tested locally
- [ ] No unrelated changes
- [ ] Commit messages are clear
- [ ] Documentation updated if needed

---

## Common Commands

```bash
# Check current branch
git branch

# See what changed
git diff

# See commit history
git log --oneline

# See remote repositories
git remote -v

# Undo uncommitted changes
git checkout -- filename

# See all branches (local and remote)
git branch -a
```

---

## Workflow Diagram

```
main branch (stable)
    |
    |--- Create feature branch
    |
feature/color-coding
    |
    |--- Make changes
    |--- Commit
    |--- Commit
    |--- Push to GitHub
    |
    |--- Create PR on GitHub
    |--- Review changes
    |--- Merge PR
    |
main branch (updated)
    |
    |--- Pull changes locally
    |--- Delete feature branch
```

---

## Example: Adding a New Feature

Let's say you want to add task priorities:

```bash
# 1. Create branch
git checkout -b feature/task-priorities

# 2. Code the feature
# Edit task_manager.py to add priority field

# 3. Test it
python task_manager.py add "High priority task" --priority high
python task_manager.py list

# 4. Commit
git add task_manager.py
git commit -m "Add priority levels to tasks

- Added priority field (high/medium/low)
- Updated add command to accept --priority flag
- Display priority in list view with color coding
- Default priority is medium if not specified"

# 5. Push
git push origin feature/task-priorities

# 6. Create PR on GitHub
# Review, then merge

# 7. Sync local
git checkout main
git pull origin main
git branch -d feature/task-priorities
```

---

## Troubleshooting

### "Branch already exists"
```bash
# Delete old branch first
git branch -d feature/old-name
# Then create new one
git checkout -b feature/new-name
```

### "Cannot push - rejected"
```bash
# Pull latest changes first
git pull origin main
# Then push again
git push origin feature/name
```

### "Merge conflicts"
```bash
# Pull main into your feature branch
git checkout feature/name
git merge main
# Resolve conflicts in files
git add resolved-file
git commit -m "Resolve merge conflicts"
git push origin feature/name
```

### "Forgot to create feature branch"
```bash
# Create branch from current state
git checkout -b feature/forgot-branch
# Your changes come with you!
```

---

## Key Principles

1. **One feature = One branch = One PR**
2. **Always branch from updated main**
3. **Test before committing**
4. **Review before merging**
5. **Keep PRs small and focused**
6. **Write clear commit messages**
7. **Delete merged branches**

---

## Next Steps

**Practice this workflow with:**
- Adding task priorities
- Adding due dates
- Adding task categories
- Implementing search/filter
- Adding data export

**Each feature = Full PR cycle practice!**

---

*Created: January 28, 2026*  
*Based on: Task Manager CLI color coding feature implementation*
