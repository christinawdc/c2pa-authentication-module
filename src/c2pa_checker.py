import subprocess
import json

def check_c2pa(file_path):
    try:
        result = subprocess.run(
            ["C:\\c2pa\\c2patool.exe", file_path, "--detailed"],
            capture_output=True,
            text=True
        )

        if not result.stdout.strip():
            return {
                "c2pa_present": False,
                "message": "No C2PA manifest found"
            }

        data = json.loads(result.stdout)

        validation_state = data.get("validation_state")

        manifests = data.get("manifests", {})

        issuer = None
        common_name = None
        software_agent = None
        digital_source_type = None

        # Extract details from first manifest
        for manifest_id, manifest in manifests.items():
            signature = manifest.get("signature", {})
            issuer = signature.get("issuer")
            common_name = signature.get("common_name")

            assertion_store = manifest.get("assertion_store", {})
            actions = assertion_store.get("c2pa.actions.v2", {}).get("actions", [])

            for action in actions:
                if isinstance(action.get("softwareAgent"), dict):
                    software_agent = action["softwareAgent"].get("name")
                else:
                    software_agent = action.get("softwareAgent")

                digital_source_type = action.get("digitalSourceType")

        # Determine AI flag
        ai_generated = False
        if digital_source_type and "trainedAlgorithmicMedia" in digital_source_type:
            ai_generated = True

        return {
            "c2pa_present": True,
            "validation_state": validation_state,
            "issuer": issuer,
            "common_name": common_name,
            "software_agent": software_agent,
            "digital_source_type": digital_source_type,
            "ai_generated_flag": ai_generated
        }

    except Exception as e:
        return {
            "c2pa_present": False,
            "error": str(e)
        }
