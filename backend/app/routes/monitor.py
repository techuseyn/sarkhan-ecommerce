import os
import subprocess
import json
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/monitor", tags=["Monitor"])


@router.get("/threat-report")
def threat_report():
    try:
        detector_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../ai-detector/detect.js")


        result = subprocess.run(
            ["node", detector_path],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            raise HTTPException(status_code=500, detail=f"Detector error: {result.stderr}")

        analysis = json.loads(result.stdout)

        return {
            "status": "ok",
            "analysis": analysis,
            "total_ips_scanned": len(analysis)
        }

    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Node.js not found")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Failed to parse detector output")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
