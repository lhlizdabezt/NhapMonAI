# Verify the license plate detector results

The continuation notebook records 9,463 validation images and 13,712 annotated plates. The README now separates the epoch 25 summary from the subsequent validation of the saved checkpoint. Both round to 99.45% mAP at 0.50 IoU for plate detection. The notebook does not measure character recognition accuracy.

Run `python scripts/check_detector_results.py` from the repository root to check both outputs. The downloadable ZIP contains the same script, the saved notebook, instructions, and the expected JSON output. The check uses only the Python standard library and never runs a notebook cell.

The [application and report downloads](https://github.com/lhlizdabezt/NhapMonAI/releases/tag/v1.1.3) and [workflow illustrations](https://github.com/lhlizdabezt/NhapMonAI/releases/tag/v1.1.4) are unchanged. The example in the README uses a synthetic plate.
