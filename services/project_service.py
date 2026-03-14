import logging.config
from flask import current_app

class ProjectService:
    def __init__(self, project_id):
        self.project_id = project_id
        self.logger = logging.getLogger(__name__)

    def get_project_details(self):
        """Fetch project details from the database."""
        try:
            project_details = current_app.project_repository.get_project_details(self.project_id)
            if project_details:
                self.logger.info(f"Project details fetched successfully for project ID: {self.project_id}")
                return project_details
            else:
                self.logger.error(f"Failed to fetch project details for project ID: {self.project_id}")
                raise ValueError(f"Project with ID {self.project_id} not found.")
        except Exception as e:
            self.logger.exception(f"Failed to fetch project details for project ID {self.project_id}: {e}")
            raise

    def update_project_status(self, new_status):
        """Update the project status in the database."""
        try:
            updated = current_app.project_repository.update_project_status(self.project_id, new_status)
            if updated:
                self.logger.info(f"Project status updated successfully for project ID: {self.project_id}")
                return True
            else:
                self.logger.error(f"Failed to update project status for project ID: {self.project_id}")
                raise ValueError(f"Failed to update status for project ID {self.project_id}")
        except Exception as e:
            self.logger.exception(f"Failed to update project status for project ID {self.project_id}: {e}")
            raise

    def add_project_member(self, user_id):
        """Add a user to the project."""
        try:
            added = current_app.project_repository.add_project_member(self.project_id, user_id)
            if added:
                self.logger.info(f"User added to project successfully for project ID: {self.project_id}")
                return True
            else:
                self.logger.error(f"Failed to add user to project for project ID: {self.project_id}")
                raise ValueError(f"Failed to add user {user_id} to project ID {self.project_id}")
        except Exception as e:
            self.logger.exception(f"Failed to add user to project for project ID {self.project_id}: {e}")
            raise

    def remove_project_member(self, user_id):
        """Remove a user from the project."""
        try:
            removed = current_app.project_repository.remove_project_member(self.project_id, user_id)
            if removed:
                self.logger.info(f"User removed from project successfully for project ID: {self.project_id}")
                return True
            else:
                self.logger.error(f"Failed to remove user from project for project ID: {self.project_id}")
                raise ValueError(f"Failed to remove user {user_id} from project ID {self.project_id}")
        except Exception as e:
            self.logger.exception(f"Failed to remove user from project for project ID {self.project_id}: {e}")
            raise

    def get_project_members(self):
        """Fetch all members of the project."""
        try:
            members = current_app.project_repository.get_project_members(self.project_id)
            if members:
                self.logger.info(f"Project members fetched successfully for project ID: {self.project_id}")
                return members
            else:
                self.logger.error(f"Failed to fetch project members for project ID: {self.project_id}")
                raise ValueError(f"No members found for project ID {self.project_id}")
        except Exception as e:
            self.logger.exception(f"Failed to fetch project members for project ID {self.project_id}: {e}")
            raise