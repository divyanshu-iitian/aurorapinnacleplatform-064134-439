from sqlalchemy.orm import Session
from .models import Project, CodeReview, Recommendation, Defect

class Repository:
    def __init__(self, session: Session):
        self.session = session

    def get_project_by_id(self, project_id: int) -> Project:
        try:
            return self.session.query(Project).filter(Project.id == project_id).first()
        except Exception as e:
            raise Exception(f"Failed to get project by ID: {e}")

    def create_code_review(self, review: CodeReview) -> CodeReview:
        try:
            self.session.add(review)
            self.session.commit()
            self.session.refresh(review)
            return review
        except Exception as e:
            self.session.rollback()
            raise Exception(f"Failed to create code review: {e}")

    def get_recommendations_by_project_id(self, project_id: int) -> list[Recommendation]:
        try:
            return self.session.query(Recommendation).filter(Recommendation.project_id == project_id).all()
        except Exception as e:
            raise Exception(f"Failed to get recommendations by project ID: {e}")

    def create_defect_prediction(self, defect: Defect) -> Defect:
        try:
            self.session.add(defect)
            self.session.commit()
            self.session.refresh(defect)
            return defect
        except Exception as e:
            self.session.rollback()
            raise Exception(f"Failed to create defect prediction: {e}")