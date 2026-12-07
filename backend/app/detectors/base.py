from abc import ABC, abstractmethod

from sqlalchemy.orm import Session

from ..models import OddsHistory


class BaseDetector(ABC):

    name = "base"

    @abstractmethod
    def detect(
        self,
        db: Session,
        history: OddsHistory,
    ):
        pass