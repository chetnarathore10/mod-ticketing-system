"""add_project_scoped_issue_config

Revision ID: adcd787260bc
Revises: 7e50922cbdd8
Create Date: 2026-02-11 07:15:20.037286

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'adcd787260bc'
down_revision: Union[str, Sequence[str], None] = '7e50922cbdd8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Create project_issue_types table
    op.create_table(
        'project_issue_types',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('project_id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('icon', sa.String(length=50), nullable=True),
        sa.Column('color', sa.String(length=20), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('display_order', sa.Integer(), nullable=False, server_default='0'),
        sa.ForeignKeyConstraint(['project_id'], ['projects.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_project_issue_types_project', 'project_issue_types', ['project_id'])
    op.create_index('ix_project_issue_types_active', 'project_issue_types', ['project_id', 'is_active'])

    # Create project_issue_statuses table
    op.create_table(
        'project_issue_statuses',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('project_id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('category', sa.String(length=50), nullable=False),
        sa.Column('color', sa.String(length=20), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('display_order', sa.Integer(), nullable=False, server_default='0'),
        sa.ForeignKeyConstraint(['project_id'], ['projects.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_project_issue_statuses_project', 'project_issue_statuses', ['project_id'])
    op.create_index('ix_project_issue_statuses_active', 'project_issue_statuses', ['project_id', 'is_active'])

    # Create project_issue_priorities table
    op.create_table(
        'project_issue_priorities',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('project_id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('level', sa.Integer(), nullable=False),
        sa.Column('color', sa.String(length=20), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('display_order', sa.Integer(), nullable=False, server_default='0'),
        sa.ForeignKeyConstraint(['project_id'], ['projects.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_project_issue_priorities_project', 'project_issue_priorities', ['project_id'])
    op.create_index('ix_project_issue_priorities_active', 'project_issue_priorities', ['project_id', 'is_active'])

    # Add new columns to issues table
    op.add_column('issues', sa.Column('start_date', sa.Date(), nullable=True))
    op.add_column('issues', sa.Column('due_date', sa.Date(), nullable=True))
    op.add_column('issues', sa.Column('extra_data', postgresql.JSONB(astext_type=sa.Text()), nullable=True))


    # Note: We cannot automatically migrate existing issues because:
    # 1. Old tables (issue_types, issue_statuses, issue_priorities) are global, not project-scoped
    # 2. We need to create project-scoped versions for each project
    # 3. This will be handled by the seed script for new installations
    # For existing installations with data, a custom data migration script would be needed

    # Drop old foreign key constraints from issues table
    op.drop_constraint('issues_issue_type_id_fkey', 'issues', type_='foreignkey')
    op.drop_constraint('issues_priority_id_fkey', 'issues', type_='foreignkey')
    op.drop_constraint('issues_status_id_fkey', 'issues', type_='foreignkey')

    # Alter column types in issues table (int -> UUID)
    op.alter_column('issues', 'issue_type_id',
                    existing_type=sa.INTEGER(),
                    type_=sa.UUID(),
                    existing_nullable=False,
                    postgresql_using='issue_type_id::text::uuid')
    op.alter_column('issues', 'priority_id',
                    existing_type=sa.INTEGER(),
                    type_=sa.UUID(),
                    existing_nullable=False,
                    postgresql_using='priority_id::text::uuid')
    op.alter_column('issues', 'status_id',
                    existing_type=sa.INTEGER(),
                    type_=sa.UUID(),
                    existing_nullable=False,
                    postgresql_using='status_id::text::uuid')

    # Add new foreign key constraints to project-scoped tables
    op.create_foreign_key('issues_issue_type_id_fkey', 'issues', 'project_issue_types', ['issue_type_id'], ['id'], ondelete='RESTRICT')
    op.create_foreign_key('issues_priority_id_fkey', 'issues', 'project_issue_priorities', ['priority_id'], ['id'], ondelete='RESTRICT')
    op.create_foreign_key('issues_status_id_fkey', 'issues', 'project_issue_statuses', ['status_id'], ['id'], ondelete='RESTRICT')

    # Drop old global tables
    op.drop_table('issue_types')
    op.drop_table('issue_statuses')
    op.drop_table('issue_priorities')


def downgrade() -> None:
    """Downgrade schema."""
    # Recreate old global tables
    op.create_table('issue_types',
        sa.Column('id', sa.INTEGER(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    op.create_table('issue_statuses',
        sa.Column('id', sa.INTEGER(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    op.create_table('issue_priorities',
        sa.Column('id', sa.INTEGER(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )

    # Drop foreign key constraints from issues table
    op.drop_constraint('issues_issue_type_id_fkey', 'issues', type_='foreignkey')
    op.drop_constraint('issues_priority_id_fkey', 'issues', type_='foreignkey')
    op.drop_constraint('issues_status_id_fkey', 'issues', type_='foreignkey')

    # Alter column types back (UUID -> int)
    op.alter_column('issues', 'issue_type_id',
                    existing_type=sa.UUID(),
                    type_=sa.INTEGER(),
                    existing_nullable=False,
                    postgresql_using='1')  # Default to 1 since we can't reverse the mapping
    op.alter_column('issues', 'priority_id',
                    existing_type=sa.UUID(),
                    type_=sa.INTEGER(),
                    existing_nullable=False,
                    postgresql_using='1')
    op.alter_column('issues', 'status_id',
                    existing_type=sa.UUID(),
                    type_=sa.INTEGER(),
                    existing_nullable=False,
                    postgresql_using='1')

    # Recreate old foreign key constraints
    op.create_foreign_key('issues_issue_type_id_fkey', 'issues', 'issue_types', ['issue_type_id'], ['id'], ondelete='RESTRICT')
    op.create_foreign_key('issues_priority_id_fkey', 'issues', 'issue_priorities', ['priority_id'], ['id'], ondelete='RESTRICT')
    op.create_foreign_key('issues_status_id_fkey', 'issues', 'issue_statuses', ['status_id'], ['id'], ondelete='RESTRICT')

    # Remove new columns from issues table
    op.drop_column('issues', 'extra_data')
    op.drop_column('issues', 'due_date')
    op.drop_column('issues', 'start_date')

    # Drop project-scoped tables
    op.drop_index('ix_project_issue_priorities_active', table_name='project_issue_priorities')
    op.drop_index('ix_project_issue_priorities_project', table_name='project_issue_priorities')
    op.drop_table('project_issue_priorities')
    
    op.drop_index('ix_project_issue_statuses_active', table_name='project_issue_statuses')
    op.drop_index('ix_project_issue_statuses_project', table_name='project_issue_statuses')
    op.drop_table('project_issue_statuses')
    
    op.drop_index('ix_project_issue_types_active', table_name='project_issue_types')
    op.drop_index('ix_project_issue_types_project', table_name='project_issue_types')
    op.drop_table('project_issue_types')
