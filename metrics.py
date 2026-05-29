import random
from datetime import datetime
from fastapi import APIRouter
from models.schemas import MetricsResponse, FeatureDrift

router = APIRouter()

FEATURE_NAMES = ["transaction_amt","merchant_cat","time_of_day","device_type","location_dist"]

BASE = {"model_name":"fraud_detection_v2","auc_roc":0.94,"precision":0.91,
        "recall":0.87,"f1":0.89,"psi_score":0.06,"predictions_per_hour":1847}


def _j(v, s=0.03):
    return round(v + random.uniform(-s, s), 3)


def _status(psi):
    return "stable" if psi < 0.1 else "warning" if psi < 0.2 else "alert"


@router.get("/", response_model=MetricsResponse)
def get_metrics():
    """Live-ish model performance metrics — values fluctuate on each call."""
    psi = round(random.uniform(0.03, 0.13), 3)
    return MetricsResponse(
        timestamp=datetime.utcnow(),
        model_name=BASE["model_name"],
        auc_roc=_j(BASE["auc_roc"], 0.02),
        precision=_j(BASE["precision"], 0.02),
        recall=_j(BASE["recall"], 0.02),
        f1=_j(BASE["f1"], 0.02),
        psi_score=psi,
        predictions_per_hour=random.randint(1500, 2200),
        drift_status=_status(psi),
        feature_drift=[
            FeatureDrift(feature=f, psi=round(random.uniform(0.02,0.18),3),
                         status=_status(round(random.uniform(0.02,0.18),3)))
            for f in FEATURE_NAMES
        ],
        volume_history=[random.randint(35, 95) for _ in range(15)],
    )


@router.get("/summary")
def get_summary():
    """Lightweight status badge endpoint."""
    psi = round(random.uniform(0.03, 0.13), 3)
    return {
        "model": "fraud_detection_v2",
        "status": _status(psi),
        "auc_roc": _j(BASE["auc_roc"], 0.02),
        "psi": psi,
        "timestamp": datetime.utcnow().isoformat(),
    }
