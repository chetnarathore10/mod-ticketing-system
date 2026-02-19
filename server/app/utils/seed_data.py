import sys
import os
import random
from datetime import datetime, timezone, timedelta
from sqlalchemy.orm import Session

# Add the server directory to sys.path to allow imports from app
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.core import security
from app.core.database import SessionLocal
from app.models.users import User
from app.models.roles import Role
from app.models.user_roles import UserRole
from app.models.projects import Project
from app.models.project_members import ProjectMember
from app.models.issues import Issue
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.models.project_issue_types import ProjectIssueType
from app.models.comments import Comment
from app.models.issue_activity_logs import IssueActivityLog


def seed_data():
    db: Session = SessionLocal()
    try:
        print("Starting comprehensive TaskBoard seed process...")
        
        # 1. Seed Global Roles (admin, user)
        print("\nSeeding global roles...")
        roles_list = ["admin", "user"]
        role_objs = {}
        for r in roles_list:
            role = db.query(Role).filter(Role.name == r).first()
            if not role:
                role = Role(name=r)
                db.add(role)
                db.flush()
            role_objs[r] = role
        print(f"  - Seeded {len(roles_list)} global roles")

        # 2. Seed Users with realistic names (75 users total - 3x increase)
        print("\nSeeding users...")
        users_data = [
            {"name": "Rohan Sharma", "email": "rohan@taskboard.com", "global_role": "admin"},
            {"name": "Ashutosh Patel", "email": "ashutosh@taskboard.com", "global_role": "user"},
            {"name": "Rahul Kumar", "email": "rahul@taskboard.com", "global_role": "user"},
            {"name": "John Smith", "email": "john@taskboard.com", "global_role": "user"},
            {"name": "Rohit Verma", "email": "rohit@taskboard.com", "global_role": "user"},
            {"name": "Virat Singh", "email": "virat@taskboard.com", "global_role": "user"},
            {"name": "Ben Taylor", "email": "ben@taskboard.com", "global_role": "user"},
            {"name": "David Johnson", "email": "david@taskboard.com", "global_role": "user"},
            {"name": "William Brown", "email": "william@taskboard.com", "global_role": "user"},
            {"name": "Priya Desai", "email": "priya@taskboard.com", "global_role": "user"},
            {"name": "Ananya Rao", "email": "ananya@taskboard.com", "global_role": "user"},
            {"name": "Vikram Mehta", "email": "vikram@taskboard.com", "global_role": "user"},
            {"name": "Sanya Gupta", "email": "sanya@taskboard.com", "global_role": "user"},
            {"name": "Arjun Malhotra", "email": "arjun@taskboard.com", "global_role": "user"},
            {"name": "Kavita Iyer", "email": "kavita@taskboard.com", "global_role": "user"},
            {"name": "Ishaan Reddy", "email": "ishaan@taskboard.com", "global_role": "user"},
            {"name": "Deepika Padukone", "email": "deepika@taskboard.com", "global_role": "user"},
            {"name": "Ranbir Kapoor", "email": "ranbir@taskboard.com", "global_role": "user"},
            {"name": "Alia Bhatt", "email": "alia@taskboard.com", "global_role": "user"},
            {"name": "Shahrukh Khan", "email": "srk@taskboard.com", "global_role": "user"},
            {"name": "Suresh Raina", "email": "suresh@taskboard.com", "global_role": "user"},
            {"name": "Mithali Raj", "email": "mithali@taskboard.com", "global_role": "user"},
            {"name": "Hardik Pandya", "email": "hardik@taskboard.com", "global_role": "user"},
            {"name": "Smriti Mandhana", "email": "smriti@taskboard.com", "global_role": "user"},
            {"name": "Jasprit Bumrah", "email": "jasprit@taskboard.com", "global_role": "user"},
            # Additional 50 users for 3x expansion
            {"name": "Emma Watson", "email": "emma.watson@taskboard.com", "global_role": "user"},
            {"name": "Liam Chen", "email": "liam.chen@taskboard.com", "global_role": "user"},
            {"name": "Sophia Martinez", "email": "sophia.martinez@taskboard.com", "global_role": "user"},
            {"name": "Noah Anderson", "email": "noah.anderson@taskboard.com", "global_role": "user"},
            {"name": "Olivia Thompson", "email": "olivia.thompson@taskboard.com", "global_role": "user"},
            {"name": "Ethan Garcia", "email": "ethan.garcia@taskboard.com", "global_role": "user"},
            {"name": "Ava Rodriguez", "email": "ava.rodriguez@taskboard.com", "global_role": "user"},
            {"name": "Mason Lee", "email": "mason.lee@taskboard.com", "global_role": "user"},
            {"name": "Isabella White", "email": "isabella.white@taskboard.com", "global_role": "user"},
            {"name": "Lucas Harris", "email": "lucas.harris@taskboard.com", "global_role": "user"},
            {"name": "Aditya Kapoor", "email": "aditya.kapoor@taskboard.com", "global_role": "user"},
            {"name": "Neha Sharma", "email": "neha.sharma@taskboard.com", "global_role": "user"},
            {"name": "Karan Singh", "email": "karan.singh@taskboard.com", "global_role": "user"},
            {"name": "Pooja Nair", "email": "pooja.nair@taskboard.com", "global_role": "user"},
            {"name": "Amit Patel", "email": "amit.patel@taskboard.com", "global_role": "user"},
            {"name": "Riya Deshmukh", "email": "riya.deshmukh@taskboard.com", "global_role": "user"},
            {"name": "Varun Reddy", "email": "varun.reddy@taskboard.com", "global_role": "user"},
            {"name": "Sneha Iyer", "email": "sneha.iyer@taskboard.com", "global_role": "user"},
            {"name": "Rohan Gupta", "email": "rohan.gupta@taskboard.com", "global_role": "user"},
            {"name": "Tanvi Joshi", "email": "tanvi.joshi@taskboard.com", "global_role": "user"},
            {"name": "James Wilson", "email": "james.wilson@taskboard.com", "global_role": "user"},
            {"name": "Charlotte Moore", "email": "charlotte.moore@taskboard.com", "global_role": "user"},
            {"name": "Benjamin Taylor", "email": "benjamin.taylor@taskboard.com", "global_role": "user"},
            {"name": "Amelia Thomas", "email": "amelia.thomas@taskboard.com", "global_role": "user"},
            {"name": "Alexander Jackson", "email": "alexander.jackson@taskboard.com", "global_role": "user"},
            {"name": "Mia Martin", "email": "mia.martin@taskboard.com", "global_role": "user"},
            {"name": "Daniel Lewis", "email": "daniel.lewis@taskboard.com", "global_role": "user"},
            {"name": "Harper Walker", "email": "harper.walker@taskboard.com", "global_role": "user"},
            {"name": "Matthew Hall", "email": "matthew.hall@taskboard.com", "global_role": "user"},
            {"name": "Evelyn Allen", "email": "evelyn.allen@taskboard.com", "global_role": "user"},
            {"name": "Sebastian Young", "email": "sebastian.young@taskboard.com", "global_role": "user"},
            {"name": "Aria King", "email": "aria.king@taskboard.com", "global_role": "user"},
            {"name": "Jack Wright", "email": "jack.wright@taskboard.com", "global_role": "user"},
            {"name": "Luna Scott", "email": "luna.scott@taskboard.com", "global_role": "user"},
            {"name": "Henry Green", "email": "henry.green@taskboard.com", "global_role": "user"},
            {"name": "Chloe Adams", "email": "chloe.adams@taskboard.com", "global_role": "user"},
            {"name": "Owen Baker", "email": "owen.baker@taskboard.com", "global_role": "user"},
            {"name": "Zoe Nelson", "email": "zoe.nelson@taskboard.com", "global_role": "user"},
            {"name": "Leo Carter", "email": "leo.carter@taskboard.com", "global_role": "user"},
            {"name": "Lily Mitchell", "email": "lily.mitchell@taskboard.com", "global_role": "user"},
            {"name": "Ryan Perez", "email": "ryan.perez@taskboard.com", "global_role": "user"},
            {"name": "Grace Roberts", "email": "grace.roberts@taskboard.com", "global_role": "user"},
            {"name": "Nathan Turner", "email": "nathan.turner@taskboard.com", "global_role": "user"},
            {"name": "Ella Phillips", "email": "ella.phillips@taskboard.com", "global_role": "user"},
            {"name": "Isaac Campbell", "email": "isaac.campbell@taskboard.com", "global_role": "user"},
            {"name": "Scarlett Parker", "email": "scarlett.parker@taskboard.com", "global_role": "user"},
            {"name": "Caleb Evans", "email": "caleb.evans@taskboard.com", "global_role": "user"},
            {"name": "Victoria Edwards", "email": "victoria.edwards@taskboard.com", "global_role": "user"},
            {"name": "Gabriel Collins", "email": "gabriel.collins@taskboard.com", "global_role": "user"},
            {"name": "Penelope Stewart", "email": "penelope.stewart@taskboard.com", "global_role": "user"},
        ]
        
        user_objs = []
        for u_data in users_data:
            user = db.query(User).filter(User.email == u_data["email"]).first()
            if not user:
                user = User(
                    name=u_data["name"],
                    email=u_data["email"],
                    password_hash=security.get_password_hash("password@1234")
                )
                db.add(user)
                db.flush()
                
                # Assign Global Role via user_roles table
                user_role = db.query(UserRole).filter(
                    UserRole.user_id == user.id,
                    UserRole.role_id == role_objs[u_data["global_role"]].id
                ).first()
                if not user_role:
                    user_role = UserRole(
                        user_id=user.id,
                        role_id=role_objs[u_data["global_role"]].id
                    )
                    db.add(user_role)
                
                print(f"  - Created user: {u_data['name']} ({u_data['global_role']})")
            else:
                user_objs.append(user)
                # Update password for existing seeded users
                user.password_hash = security.get_password_hash("password@1234")
            if user not in user_objs:
                user_objs.append(user)

        admin_user = user_objs[0]  # Rohan is admin

        # 3. Seed Projects
        print("\nSeeding projects...")
        projects_data = [
            {
                "name": "TaskBoard Platform",
                "key": "TASK",
                "description": "Core platform development for the TaskBoard ticketing system with modern UI/UX and real-time collaboration features.",
            },
            {
                "name": "Mobile App Development",
                "key": "MOBILE",
                "description": "Native mobile applications for iOS and Android with offline support and push notifications.",
            },
            {
                "name": "Analytics Dashboard",
                "key": "ANALYTICS",
                "description": "Business intelligence dashboard with advanced reporting, data visualization, and predictive analytics.",
            },
            {
                "name": "Cloud Migration",
                "key": "CLOUD",
                "description": "Moving legacy infrastructure to AWS with auto-scaling and serverless components.",
            },
            {
                "name": "API Gateway",
                "key": "API",
                "description": "Centralized API gateway for microservices with rate limiting and authentication.",
            },
            {
                "name": "DevOps Automation",
                "key": "DEVOPS",
                "description": "CI/CD pipeline automation and infrastructure as code implementation.",
            },
        ]

        proj_objs = []
        for p_data in projects_data:
            project = db.query(Project).filter(Project.name == p_data["name"]).first()
            if not project:
                project = Project(
                    name=p_data["name"],
                    key=p_data["key"],
                    description=p_data["description"],
                    status="active",
                    created_by=admin_user.id
                )
                db.add(project)
                db.flush()
                print(f"  - Created project: {project.name} ({project.key})")
            proj_objs.append(project)

        # 4. Seed Project-Scoped Issue Configurations
        print("\nSeeding project-scoped issue configurations...")
        
        # Define all available configurations with more variety and diverse colors
        all_types = [
            {"name": "Bug", "icon": "BUG", "color": "#e74c3c", "display_order": 0},
            {"name": "Task", "icon": "TASK", "color": "#3498db", "display_order": 1},
            {"name": "Enhancement", "icon": "ENHANCE", "color": "#9b59b6", "display_order": 2},
            {"name": "Feature", "icon": "FEATURE", "color": "#2ecc71", "display_order": 3},
            {"name": "Story", "icon": "STORY", "color": "#1abc9c", "display_order": 4},
            {"name": "Epic", "icon": "EPIC", "color": "#e67e22", "display_order": 5},
            {"name": "Spike", "icon": "SPIKE", "color": "#f39c12", "display_order": 6},
            {"name": "Subtask", "icon": "SUBTASK", "color": "#95a5a6", "display_order": 7},
        ]
        
        all_statuses = [
            {"name": "Backlog", "category": "todo", "color": "#95a5a6", "display_order": 0},
            {"name": "To Do", "category": "todo", "color": "#7f8c8d", "display_order": 1},
            {"name": "In Progress", "category": "in_progress", "color": "#3498db", "display_order": 2},
            {"name": "In Review", "category": "in_progress", "color": "#9b59b6", "display_order": 3},
            {"name": "Testing", "category": "in_progress", "color": "#f39c12", "display_order": 4},
            {"name": "Blocked", "category": "blocked", "color": "#e74c3c", "display_order": 5},
            {"name": "Done", "category": "done", "color": "#2ecc71", "display_order": 6},
            {"name": "Resolved", "category": "done", "color": "#27ae60", "display_order": 7},
            {"name": "Closed", "category": "done", "color": "#16a085", "display_order": 8},
        ]
        
        all_priorities = [
            {"name": "Lowest", "level": 1, "color": "#dcdde1", "display_order": 0},
            {"name": "Trivial", "level": 2, "color": "#bdc3c7", "display_order": 1},
            {"name": "Minor", "level": 3, "color": "#a4b0be", "display_order": 2},
            {"name": "Low", "level": 4, "color": "#3498db", "display_order": 3},
            {"name": "Medium", "level": 5, "color": "#f39c12", "display_order": 4},
            {"name": "High", "level": 6, "color": "#e67e22", "display_order": 5},
            {"name": "Major", "level": 7, "color": "#e84118", "display_order": 6},
            {"name": "Critical", "level": 8, "color": "#c0392b", "display_order": 7},
            {"name": "Blocker", "level": 9, "color": "#2f3640", "display_order": 8},
        ]
        
        # Create different configurations for each project
        for idx, project in enumerate(proj_objs):
            # Each project gets 4-5 types
            # Always include Bug and Task, then randomly select 2-3 others
            base_types = [t for t in all_types if t["name"] in ["Bug", "Task"]]
            optional_types = [t for t in all_types if t["name"] not in ["Bug", "Task"]]
            num_additional = random.randint(2, 3)  # 2-3 additional types (total 4-5)
            selected_types = base_types + random.sample(optional_types, num_additional)
            
            # Each project gets 6-8 statuses
            # Always include at least one from each category
            todo_statuses = [s for s in all_statuses if s["category"] == "todo"]
            in_progress_statuses = [s for s in all_statuses if s["category"] == "in_progress"]
            done_statuses = [s for s in all_statuses if s["category"] == "done"]
            blocked_statuses = [s for s in all_statuses if s["category"] == "blocked"]
            
            # Ensure total is 6-8 statuses
            num_statuses = random.randint(6, 8)
            selected_statuses = (
                random.sample(todo_statuses, min(2, len(todo_statuses))) +
                random.sample(in_progress_statuses, min(3, len(in_progress_statuses))) +
                random.sample(done_statuses, min(2, len(done_statuses))) +
                (random.sample(blocked_statuses, 1) if num_statuses >= 7 else [])
            )
            # Trim to exact count if needed
            selected_statuses = selected_statuses[:num_statuses]
            
            # Each project gets 5-7 priorities (subset of all_priorities)
            num_priorities = random.randint(5, 7)
            selected_priorities = random.sample(all_priorities, num_priorities)
            
            # Create issue types for project
            for type_data in selected_types:
                existing = db.query(ProjectIssueType).filter(
                    ProjectIssueType.project_id == project.id,
                    ProjectIssueType.name == type_data["name"]
                ).first()
                if not existing:
                    issue_type = ProjectIssueType(
                        project_id=project.id,
                        **type_data
                    )
                    db.add(issue_type)
            
            # Create issue statuses for project
            for status_data in selected_statuses:
                existing = db.query(ProjectIssueStatus).filter(
                    ProjectIssueStatus.project_id == project.id,
                    ProjectIssueStatus.name == status_data["name"]
                ).first()
                if not existing:
                    issue_status = ProjectIssueStatus(
                        project_id=project.id,
                        **status_data
                    )
                    db.add(issue_status)
            
            # Create issue priorities for project
            for priority_data in selected_priorities:
                existing = db.query(ProjectIssuePriority).filter(
                    ProjectIssuePriority.project_id == project.id,
                    ProjectIssuePriority.name == priority_data["name"]
                ).first()
                if not existing:
                    issue_priority = ProjectIssuePriority(
                        project_id=project.id,
                        **priority_data
                    )
                    db.add(issue_priority)
            
            db.flush()
            print(f"  - Created {len(selected_types)} types, {len(selected_statuses)} statuses, {len(selected_priorities)} priorities for {project.name}")

        # 7. Seed Project Members with different roles per project
        print("\nSeeding project members...")
        project_roles = ["project_manager", "product_manager", "qa", "frontend", "backend", "devops", "designer"]
        
        for project in proj_objs:
            assigned_user_ids = set()
            
            # Assign a project manager first
            pm_candidate = random.choice(user_objs[1:10]) # Pick from the first 10 users
            member = db.query(ProjectMember).filter(
                ProjectMember.project_id == project.id,
                ProjectMember.user_id == pm_candidate.id
            ).first()
            if not member:
                member = ProjectMember(
                    project_id=project.id,
                    user_id=pm_candidate.id,
                    role="project_manager"
                )
                db.add(member)
            assigned_user_ids.add(pm_candidate.id)

            # Assign a product manager
            prod_m_candidate = random.choice(user_objs[10:15])
            member = db.query(ProjectMember).filter(
                ProjectMember.project_id == project.id,
                ProjectMember.user_id == prod_m_candidate.id
            ).first()
            if not member:
                member = ProjectMember(
                    project_id=project.id,
                    user_id=prod_m_candidate.id,
                    role="product_manager"
                )
                db.add(member)
            assigned_user_ids.add(prod_m_candidate.id)

            # Admin is part of all projects as backend lead
            member = db.query(ProjectMember).filter(
                ProjectMember.project_id == project.id,
                ProjectMember.user_id == admin_user.id
            ).first()
            if not member:
                member = ProjectMember(
                    project_id=project.id,
                    user_id=admin_user.id,
                    role="backend"
                )
                db.add(member)
            assigned_user_ids.add(admin_user.id)
            
            # Assign other users to projects with random roles
            member_count = 0
            for user in user_objs[1:]:  # Skip admin
                if user.id in assigned_user_ids:
                    continue

                # Each user is in 1-3 projects randomly
                if random.random() < 0.6:  # 60% chance to be in this project
                    # Check if already a member in DB
                    existing_member = db.query(ProjectMember).filter(
                        ProjectMember.project_id == project.id,
                        ProjectMember.user_id == user.id
                    ).first()
                    
                    if not existing_member:
                        member = ProjectMember(
                            project_id=project.id,
                            user_id=user.id,
                            role=random.choice(project_roles[2:]) # Skip managers
                        )
                        db.add(member)
                        assigned_user_ids.add(user.id)
                        member_count += 1
                        
                        # Batch commit every 20 members to avoid parameter limit
                        if member_count % 20 == 0:
                            db.commit()
            
            # Commit after each project to avoid parameter limit
            db.commit()
            print(f"  - Assigned {len(assigned_user_ids)} users to {project.name}")


        # 8. Seed Issues (25-40 per project)
        print("\nSeeding issues...")
        
        issue_templates = [
            {"title": "Login page not responsive on mobile devices", "type": "Bug", "priority": "High"},
            {"title": "Implement user authentication with OAuth2", "type": "Feature", "priority": "Critical"},
            {"title": "Database query optimization for dashboard", "type": "Enhancement", "priority": "Medium"},
            {"title": "Add dark mode support", "type": "Feature", "priority": "Low"},
            {"title": "Fix memory leak in background sync", "type": "Bug", "priority": "Critical"},
            {"title": "Update API documentation", "type": "Task", "priority": "Low"},
            {"title": "Implement real-time notifications", "type": "Feature", "priority": "High"},
            {"title": "Refactor authentication module", "type": "Enhancement", "priority": "Medium"},
            {"title": "Add unit tests for user service", "type": "Task", "priority": "Medium"},
            {"title": "Fix broken image uploads", "type": "Bug", "priority": "High"},
            {"title": "Implement search functionality", "type": "Feature", "priority": "Medium"},
            {"title": "Optimize bundle size", "type": "Enhancement", "priority": "Low"},
            {"title": "Add email notification system", "type": "Feature", "priority": "High"},
            {"title": "Fix timezone issues in reports", "type": "Bug", "priority": "Medium"},
            {"title": "Create user onboarding flow", "type": "Task", "priority": "High"},
            {"title": "Add support for bulk actions", "type": "Feature", "priority": "Medium"},
            {"title": "Fix race condition in comment thread", "type": "Bug", "priority": "Critical"},
            {"title": "Implement data export to Excel", "type": "Feature", "priority": "Medium"},
            {"title": "Update dependencies to latest versions", "type": "Task", "priority": "Low"},
            {"title": "Improve error handling in form submission", "type": "Enhancement", "priority": "Medium"},
            {"title": "Fix CSS flickering on initial load", "type": "Bug", "priority": "Low"},
            {"title": "Implement session timeout warning", "type": "Feature", "priority": "Low"},
            {"title": "Add logging for critical API routes", "type": "Task", "priority": "Medium"},
            {"title": "Optimze images for faster loading", "type": "Enhancement", "priority": "Medium"},
            {"title": "Fix broken breadcrumbs navigation", "type": "Bug", "priority": "Low"},
        ]

        descriptions = [
            "This issue needs immediate attention as it affects user experience significantly.",
            "After investigation, we found that this requires a comprehensive solution.",
            "Users have reported this multiple times. Priority should be high.",
            "This is a nice-to-have feature that will improve overall UX.",
            "Critical bug affecting production environment. Needs hotfix.",
            "Documentation is outdated and needs to be updated with latest changes.",
            "This feature has been requested by multiple enterprise clients.",
            "Code refactoring needed to improve maintainability and performance.",
            "Test coverage is currently low. We need to add comprehensive tests.",
            "Several users are unable to complete this workflow due to this bug.",
            "The root cause seems to be related to the recent state management changes.",
            "Performance metrics show a significant drop during peak hours.",
            "We need to ensure backward compatibility while implementing this.",
            "The UI should be updated to match the latest design guidelines.",
            "Edge cases need to be handled more gracefully to avoid crashes.",
        ]

        for project in proj_objs:
            # Get project-scoped configurations for this project
            project_types = db.query(ProjectIssueType).filter(
                ProjectIssueType.project_id == project.id,
                ProjectIssueType.is_active == True
            ).all()
            project_statuses = db.query(ProjectIssueStatus).filter(
                ProjectIssueStatus.project_id == project.id,
                ProjectIssueStatus.is_active == True
            ).all()
            project_priorities = db.query(ProjectIssuePriority).filter(
                ProjectIssuePriority.project_id == project.id,
                ProjectIssuePriority.is_active == True
            ).all()
            
            # Create lookup dictionaries
            type_lookup = {t.name: t for t in project_types}
            status_lookup = {s.name: s for s in project_statuses}
            priority_lookup = {p.name: p for p in project_priorities}
            
            # Get project members for this project
            project_members = db.query(ProjectMember).filter(
                ProjectMember.project_id == project.id
            ).all()
            
            if not project_members:
                continue
            
            member_users = [db.query(User).filter(User.id == pm.user_id).first() for pm in project_members]
            
            # 3x increase: 75-120 issues per project (was 25-40)
            num_issues = random.randint(75, 120)
            
            for i in range(num_issues):
                template = random.choice(issue_templates)
                
                # Use a counter to make titles unique
                issue_title = f"{template['title']} - {project.name} {i+1}"
                
                issue = db.query(Issue).filter(
                    Issue.project_id == project.id,
                    Issue.title == issue_title
                ).first()
                
                if not issue:
                    reporter = random.choice(member_users)
                    assignee = random.choice(member_users) if random.random() < 0.8 else None
                    
                    status_choice = random.choice(list(status_lookup.keys()))
                    
                    # Generate realistic dates for some issues (60% chance)
                    start_date = None
                    due_date = None
                    if random.random() < 0.6:
                        # Start date between 30 days ago and 10 days in the future
                        days_offset = random.randint(-30, 10)
                        start_date = (datetime.now(timezone.utc) + timedelta(days=days_offset)).date()
                        
                        # Due date 7-60 days after start date
                        if start_date:
                            due_days = random.randint(7, 60)
                            due_date = start_date + timedelta(days=due_days)
                    
                    # Generate extra_data for some issues (40% chance)
                    extra_data = {}
                    if random.random() < 0.4:
                        extra_data = {
                            "story_points": random.choice([1, 2, 3, 5, 8, 13]),
                            "labels": random.sample(["frontend", "backend", "database", "ui", "api", "security", "performance"], k=random.randint(1, 3)),
                            "estimated_hours": random.randint(2, 40)
                        }
                    
                    # Check if the template type exists for this project, otherwise use a random available type
                    if template["type"] in type_lookup:
                        selected_type = type_lookup[template["type"]]
                    else:
                        # Fallback to a random available type
                        selected_type = random.choice(project_types)
                    
                    # Use random priority instead of template priority for variation
                    selected_priority = random.choice(project_priorities)
                    
                    issue = Issue(
                        project_id=project.id,
                        issue_number=i + 1,  # Sequential issue number per project
                        title=issue_title,
                        description=random.choice(descriptions),
                        issue_type_id=selected_type.id,
                        priority_id=selected_priority.id,
                        status_id=status_lookup[status_choice].id,
                        reporter_id=reporter.id,
                        assignee_id=assignee.id if assignee else None,
                        start_date=start_date,
                        due_date=due_date,
                        extra_data=extra_data if extra_data else None
                    )
                    db.add(issue)
                    db.flush() # Ensure issue.id is populated for child objects
                    
                    # Commit every 10 issues to avoid parameter limit
                    if (i + 1) % 10 == 0:
                        db.commit()
                    
                    # Add activity log for issue creation
                    log = IssueActivityLog(
                        issue_id=issue.id,
                        changed_by=reporter.id,
                        action="Created",
                        old_value=None,
                        new_value=f"Issue created with status: {status_choice}"
                    )
                    db.add(log)
                    
                    # Add comments to some issues (70% chance)
                    if random.random() < 0.7:
                        num_comments = random.randint(1, 6)
                        comment_texts = [
                            "I've started working on this. Will update soon.",
                            "This is blocked by another issue. Need to resolve that first.",
                            "I've pushed a fix. Can someone review?",
                            "This looks good to me. Ready for testing.",
                            "Found the root cause. Working on a solution.",
                            "Tested locally. Works as expected.",
                            "We should discuss this in the next standup.",
                            "Added documentation for this feature.",
                            "This needs more investigation before we can proceed.",
                            "Deployed to staging. Ready for QA review.",
                            "I noticed a potential side effect on the analytics module.",
                            "Can we get more details on the reproduction steps?",
                            "Working on adding more unit tests for this case.",
                            "Review completed. Minimal changes requested.",
                            "This is a major improvement. Great work!",
                        ]
                        
                        for _ in range(num_comments):
                            commenter = random.choice(member_users)
                            comment = Comment(
                                issue_id=issue.id,
                                user_id=commenter.id,
                                content=random.choice(comment_texts)
                            )
                            db.add(comment)
                    
                    # Add some activity logs (50% chance for status changes)
                    if random.random() < 0.5:
                        num_logs = random.randint(1, 4)
                        actions = [
                            ("Status Changed", "Open", "In Progress"),
                            ("Priority Changed", "Low", "High"),
                            ("Assigned", None, assignee.name if assignee else "Unassigned"),
                            ("Status Changed", "In Progress", "In Review"),
                            ("Status Changed", "In Review", "Resolved"),
                            ("Status Changed", "Resolved", "Closed"),
                        ]
                        
                        for _ in range(num_logs):
                            action_data = random.choice(actions)
                            log_user = random.choice(member_users)
                            log = IssueActivityLog(
                                issue_id=issue.id,
                                changed_by=log_user.id,
                                action=action_data[0],
                                old_value=action_data[1],
                                new_value=action_data[2]
                            )
                            db.add(log)
            
            # Final commit for this project
            db.commit()
            print(f"  - Created ~{num_issues} issues for {project.name}")

        db.commit()
        print("\nComprehensive seed process completed successfully!")
        print("\nSummary:")
        print(f"  - Users: {len(user_objs)}")
        print(f"  - Projects: {len(proj_objs)}")
        print(f"  - Project-scoped configurations created for each project")
        print(f"  - Global Roles: {len(roles_list)}")
        print("\nDatabase seeded with realistic TaskBoard data!")

    except Exception as e:
        print(f"\nError seeding data: {e}")
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
