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
        print("🚀 Starting comprehensive TaskBoard seed process...")

        # 1. Seed Global Roles (admin, user)
        print("\n📊 Seeding global roles...")
        roles_list = ["admin", "user"]
        role_objs = {}
        for r in roles_list:
            role = db.query(Role).filter(Role.name == r).first()
            if not role:
                role = Role(name=r)
                db.add(role)
                db.flush()
            role_objs[r] = role
        print(f"  ✓ Seeded {len(roles_list)} global roles")

        # 2. Seed Users with realistic names (75 users total - 3x increase)
        print("\n👥 Seeding users...")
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
                
                print(f"  ✓ Created user: {u_data['name']} ({u_data['global_role']})")
            else:
                user_objs.append(user)
                # Update password for existing seeded users
                user.password_hash = security.get_password_hash("password@1234")
            if user not in user_objs:
                user_objs.append(user)

        admin_user = user_objs[0]  # Rohan is admin

        # 3. Seed Projects
        print("\n📁 Seeding projects...")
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
                print(f"  ✓ Created project: {project.name} ({project.key})")
            proj_objs.append(project)

        # 4. Seed Project-Scoped Issue Configurations
        print("\n⚙️ Seeding project-scoped issue configurations...")
        
        # Define default configurations
        default_types = [
            {"name": "Bug", "icon": "🐛", "color": "#ef4444", "display_order": 0},
            {"name": "Task", "icon": "✓", "color": "#3b82f6", "display_order": 1},
            {"name": "Enhancement", "icon": "⚡", "color": "#8b5cf6", "display_order": 2},
            {"name": "Feature", "icon": "✨", "color": "#10b981", "display_order": 3},
        ]
        
        default_statuses = [
            {"name": "Open", "category": "todo", "color": "#6b7280", "display_order": 0},
            {"name": "In Progress", "category": "in_progress", "color": "#3b82f6", "display_order": 1},
            {"name": "In Review", "category": "in_progress", "color": "#8b5cf6", "display_order": 2},
            {"name": "Resolved", "category": "done", "color": "#10b981", "display_order": 3},
            {"name": "Closed", "category": "done", "color": "#059669", "display_order": 4},
        ]
        
        default_priorities = [
            {"name": "Low", "level": 1, "color": "#6b7280", "display_order": 0},
            {"name": "Medium", "level": 2, "color": "#f59e0b", "display_order": 1},
            {"name": "High", "level": 3, "color": "#ef4444", "display_order": 2},
            {"name": "Critical", "level": 4, "color": "#dc2626", "display_order": 3},
        ]
        
        # Create configurations for each project
        for project in proj_objs:
            # Create issue types for project
            for type_data in default_types:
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
            for status_data in default_statuses:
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
            for priority_data in default_priorities:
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
            print(f"  ✓ Created issue configurations for {project.name}")

        # 7. Seed Project Members with different roles per project
        print("\n👨‍💼 Seeding project members...")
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
            for user in user_objs[1:]:  # Skip admin
                if user.id in assigned_user_ids:
                    continue

                # Each user is in 1-3 projects randomly
                if random.random() < 0.6:  # 60% chance to be in this project
                    member = ProjectMember(
                        project_id=project.id,
                        user_id=user.id,
                        role=random.choice(project_roles[2:]) # Skip managers
                    )
                    db.add(member)
                    assigned_user_ids.add(user.id)
        
        db.flush()
        print(f"  ✓ Assigned users to projects with various roles (including Managers)")

        # 8. Seed Issues (25-40 per project)
        print("\n🎫 Seeding issues...")
        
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
                    
                    issue = Issue(
                        project_id=project.id,
                        issue_number=i + 1,  # Sequential issue number per project
                        title=issue_title,
                        description=random.choice(descriptions),
                        issue_type_id=type_lookup[template["type"]].id,
                        priority_id=priority_lookup[template["priority"]].id,
                        status_id=status_lookup[status_choice].id,
                        reporter_id=reporter.id,
                        assignee_id=assignee.id if assignee else None
                    )
                    db.add(issue)
                    db.flush()
                    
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
            
            print(f"  ✓ Created ~{num_issues} issues for {project.name}")

        db.commit()
        print("\n✅ Comprehensive seed process completed successfully!")
        print("\n📊 Summary:")
        print(f"  • Users: {len(user_objs)}")
        print(f"  • Projects: {len(proj_objs)}")
        print(f"  • Project-scoped configurations created for each project")
        print(f"  • Global Roles: {len(roles_list)}")
        print("\n🎉 Database seeded with realistic TaskBoard data!")

    except Exception as e:
        print(f"\n❌ Error seeding data: {e}")
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
