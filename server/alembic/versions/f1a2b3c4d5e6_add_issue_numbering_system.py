"""add issue numbering system

Revision ID: f1a2b3c4d5e6
Revises: adcd787260bc
Create Date: 2026-02-11 07:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f1a2b3c4d5e6'
down_revision: Union[str, Sequence[str], None] = 'adcd787260bc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add key column to projects table
    op.add_column('projects', sa.Column('key', sa.String(length=10), nullable=True))
    
    # Set default keys for existing projects (if any) using a subquery
    op.execute("""
        UPDATE projects 
        SET key = subquery.generated_key
        FROM (
            SELECT id, UPPER(SUBSTRING(name FROM 1 FOR 4)) || ROW_NUMBER() OVER (ORDER BY created_at)::TEXT as generated_key
            FROM projects
            WHERE key IS NULL
        ) AS subquery
        WHERE projects.id = subquery.id
    """)
    
    # Make key non-nullable and unique
    op.alter_column('projects', 'key', nullable=False)
    op.create_unique_constraint('uq_projects_key', 'projects', ['key'])
    
    # Add issue_number column to issues table
    op.add_column('issues', sa.Column('issue_number', sa.Integer(), nullable=True))
    
    # Set issue numbers for existing issues (if any)
    op.execute("""
        UPDATE issues 
        SET issue_number = subquery.row_num
        FROM (
            SELECT id, ROW_NUMBER() OVER (PARTITION BY project_id ORDER BY created_at) as row_num
            FROM issues
        ) AS subquery
        WHERE issues.id = subquery.id
    """)
    
    # Make issue_number non-nullable
    op.alter_column('issues', 'issue_number', nullable=False)
    
    # Create unique constraint and index
    op.create_unique_constraint('uq_project_issue_number', 'issues', ['project_id', 'issue_number'])
    op.create_index('ix_issues_project_number', 'issues', ['project_id', 'issue_number'])


def downgrade() -> None:
    # Drop constraints and indexes
    op.drop_index('ix_issues_project_number', table_name='issues')
    op.drop_constraint('uq_project_issue_number', 'issues', type_='unique')
    
    # Drop columns
    op.drop_column('issues', 'issue_number')
    
    op.drop_constraint('uq_projects_key', 'projects', type_='unique')
    op.drop_column('projects', 'key')
