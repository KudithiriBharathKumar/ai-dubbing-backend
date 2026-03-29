import os

def run_pipeline(input_file, target_lang):
    print("Pipeline started...")

    # Simulated steps (AWE_T4)
    print("Audio Extraction...")
    print("Noise Suppression...")
    print("Speaker Diarization...")
    print("ASR...")
    print("Translation...")
    print("TTS...")
    print("Alignment...")

    output_path = "outputs/dubbed_output.wav"

    with open(output_path, "w") as f:
        f.write("dummy dubbed audio")

    return output_path