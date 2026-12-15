# Vietnamese Automatic License Plate Recognition with YOLO and OCR

Our seven-person team built a desktop application that reads Vietnamese license plates in images and video. A YOLO detector locates each plate. The app crops the image and passes it to an optical character recognition (OCR) engine. A separate PlateGate demo checks the resulting text against a local list of allowed plates.

[Luong Hai Long](https://github.com/lhlizdabezt) and one teammate co-developed the desktop app and the PlateGate PC demo. Long also maintained the Kaggle notebooks and packaged the applications and reports. Group 05 completed the project for Introduction to Artificial Intelligence at VNUHCM - University of Science.

[Check the detector results](#detector-validation) | [Run the desktop demo](#reproduce-the-desktop-demonstration) | [Download the report and applications](https://github.com/lhlizdabezt/NhapMonAI/releases/tag/v1.1.3)

<p align="center">
  <img src="assets/alpr-pipeline-motion.gif" alt="A synthetic plate passes through detection, text recognition, and a local gate check" width="900" />
</p>

## How the demo works

The Python app uses OpenCV for images and video. Ultralytics YOLO returns bounding boxes for potential plates. FastALPR DefaultOCR or fast-plate-ocr reads each crop. The app normalizes the text before displaying the result. PlateGate receives a plate string over HTTP and returns a decision. The desktop app can run without the gate demo.

## Detector validation

The [continuation notebook](Group5_Notebook_IPYNB/Group5_Notebook02_ContinuationTraining.ipynb) evaluates YOLOv9s on **9,463 validation images with 13,712 annotated plates**. The final epoch, 25, had the highest mean average precision (mAP) across intersection over union (IoU) thresholds from 0.50 through 0.95. The notebook also evaluated the saved `best.pt` checkpoint in a separate call. The two outputs differ slightly.

| Metric | Epoch 25 summary | Separate checkpoint validation |
| --- | ---: | ---: |
| Precision | 0.99448 | 0.99433 |
| Recall | 0.99373 | 0.99358 |
| mAP at IoU 0.50 | 0.99450 | 0.99449 |
| mAP at IoU 0.50 to 0.95 | 0.77006 | 0.77010 |

Both runs round to **99.45% mAP at IoU 0.50**. This measures how well the detector located plates. Neither run measured exact plate transcription or the accuracy of gate decisions.

<p align="center">
  <img src="assets/alpr-review-card.svg" alt="Epoch 25 validation results for the single-class license plate detector" width="900" />
</p>

### Check the saved results

Run this command from the repository root with Python 3.10 or later. It needs only the standard library.

```bash
python scripts/check_detector_results.py
```

The [script](scripts/check_detector_results.py) reads the saved notebook output as JSON and prints the two records. It exits with an error if the counts or the metrics rounded to five decimal places differ from the table. It does not execute notebook cells, download images, or run inference. The Kaggle notebook documents the original training environment.

## Application screenshots and training curves

| Python Desktop Application | Video Inference Output |
|---|---|
| ![Python desktop application for Vietnamese license plate recognition](Group5_BaoCaoNhapMonAI/assets/python_gui.png) | ![YOLO and OCR output on project video data](Group5_BaoCaoNhapMonAI/assets/video_yolo_ocr_fastalpr.png) |

| Continuation-Training Curves | Detector Confusion Matrix |
|---|---|
| ![YOLO continuation-training result curves](Group5_BaoCaoNhapMonAI/assets/results_continue_v65.png) | ![YOLO detector confusion matrix](Group5_BaoCaoNhapMonAI/assets/confusion_matrix.png) |

| OCR Demonstration | Training from a checkpoint |
|---|---|
| ![OCR demonstration on a detected Vietnamese license plate](Group5_BaoCaoNhapMonAI/assets/ocr_demo_01.png) | ![Training continuation from the project checkpoint](Group5_BaoCaoNhapMonAI/assets/25EpochContiniousCheckpoint.png) |

| Mobile Scan Demonstration | PlateGate PC Demonstration |
|---|---|
| ![Mobile scan demonstration for the PlateGate workflow](Group5_BaoCaoNhapMonAI/assets/android_gate_scan_demo.jpg) | ![PlateGate PC allow-list control demonstration](Group5_BaoCaoNhapMonAI/assets/pc_gate_control_demo.png) |

## Repository guide

```text
NhapMonAI/
|-- Academic_Deliverables/             # Assignment and seminar presentation files
|-- AppPythonPlateGatePC/              # PlateGate PC LAN demonstration
|-- AppPythonYOLO_OCR/                 # Desktop app, checkpoints, FFmpeg, notebooks, and outputs
|-- assets/                            # Workflow and validation figures
|-- Group5_BaoCaoNhapMonAI/            # Typst report source, bibliography, and figures
|-- Group5_Notebook_IPYNB/             # Initial and continuation-training notebooks
|-- HinhAnhBaoCao/                     # Report and presentation screenshots
|-- Group5_BaoCaoSeminarNhapMonAI.pdf  # Seminar report
|-- Typst Guide.pdf                    # Typst reference used with the report workflow
|-- v65.pt                             # Detector checkpoint
|-- scripts/                           # Saved validation check and GIF renderer
|-- RELEASE_NOTES.md                   # Current release scope and verification record
`-- README.md
```

Large checkpoints, application archives, and FFmpeg executables are managed with Git LFS. Install Git LFS before cloning.

## Reproduce the Desktop Demonstration

### 1. Clone the complete repository

```bash
git lfs install
git clone https://github.com/lhlizdabezt/NhapMonAI.git
cd NhapMonAI
git lfs pull
```

### 2. Install the Python dependencies

Use Windows Command Prompt for this step and keep the same window open for step 3.

```bat
cd AppPythonYOLO_OCR
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

### 3. Start the desktop application

```bat
python Group5_AppPython_YOLO_OCR.py
```

Check the selected detector file before opening an image or video. The app can load different checkpoints. A local file named `best.pt` alone does not establish that it matches the notebook run.

### 4. Start the PlateGate PC demonstration

Open a second terminal in the repository root. The PlateGate interface uses
Tkinter and can run independently of the detector application.

```bash
cd AppPythonPlateGatePC/PlateGatePC
python Group5_AppPYMoRongThucTe.py
```

The local demonstration exposes `GET /health` and `POST /scan` on port `8765`.
Add the synthetic value `DEMO001` through the app's allowlist panel, then run the
following commands from PowerShell. The scan should return an allowed decision.

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8765/health"
Invoke-RestMethod -Uri "http://127.0.0.1:8765/scan" -Method Post -ContentType "application/json" -Body '{"plate":"DEMO001","score":0.99,"source":"manual-test"}'
```

## Notebooks and references

| Resource | Purpose |
|---|---|
| [`Group5_Notebook01_FirstTraining.ipynb`](Group5_Notebook_IPYNB/Group5_Notebook01_FirstTraining.ipynb) | Initial YOLO training run |
| [`Group5_Notebook02_ContinuationTraining.ipynb`](Group5_Notebook_IPYNB/Group5_Notebook02_ContinuationTraining.ipynb) | Continuation training from a checkpoint |
| [`group-5-vietnamese-license-plates-detection-lhl.ipynb`](AppPythonYOLO_OCR/group-5-vietnamese-license-plates-detection-lhl.ipynb) | Earlier training log |
| [Kaggle profile](https://www.kaggle.com/luonghailong/code) | Training workspace |
| [Project dataset folder](https://drive.google.com/drive/folders/1xBDnh_NdHC5JePgazb0ZRDhu6Jpbo3sT?usp=drive_link) | Dataset access depends on sharing settings |
| [FastALPR](https://github.com/ankandrew/fast-alpr) | ALPR framework reference |
| [fast-plate-ocr](https://github.com/ankandrew/fast-plate-ocr) | OCR component reference |

Paths in the notebooks reflect the original Kaggle or local environment and may require adjustment on another computer.

## Reports and downloads

| Artifact | Review Purpose |
|---|---|
| [Seminar report PDF](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.3/Group5_BaoCaoSeminarNhapMonAI.pdf) | Project objective, method, results, and limitations |
| [Seminar slide deck](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.3/Group5_SlideSeminarNhapMonAI.pptx) | Course presentation |
| [Python app archive](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.3/AppPythonYOLO_OCR.7z) | Desktop inference application |
| [PlateGate PC archive](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.3/AppPythonPlateGatePC.zip) | LAN demonstration application |
| [Workflow GIF](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.4/alpr-pipeline-motion.gif) | Animated recognition and gate workflow with a synthetic example |
| [Detector results SVG](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.4/alpr-review-card.svg) | Validation metrics for YOLO plate detection |
| [Project overview SVG](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.4/portfolio-motion.svg) | Tools and project components |
| [Packaged source and models](https://github.com/lhlizdabezt/NhapMonAI/releases/download/v1.1.3/NhapMonAI-source.zip) | Application source snapshot with Git LFS assets included |

## Frequently asked questions

**Can the application read every plate it detects?**

Glare, motion blur, occlusion, and steep viewing angles can leave a plate legible enough for localization but unreadable to the OCR engine. Compare the crop with its transcription to distinguish a detection error from a reading error.

**What does a successful PlateGate test show?**

The example checks that the local application receives a synthetic plate and looks it up correctly. It does not test a camera, a physical gate, or real traffic. Use a private test network.

**Why is a checkpoint a small text file?**

Git LFS may have checked out a pointer. Run `git lfs pull` and then `git lfs fsck` from the repository root. The [application archives](https://github.com/lhlizdabezt/NhapMonAI/releases/tag/v1.1.3) provide an alternative download. Dataset permissions are separate.

**Where is the code license?**

This academic repository has no project-wide open-source license. Third-party packages and data have their own terms.

## Team

Group 05 members were Mai Xuan Khang, Truong Quang Vu, Ly Phi Hung, Van Dinh Nam, Tran Si Nam, [Luong Hai Long](https://github.com/lhlizdabezt), and Le Tan Phi Pha.

## Contact

| Channel | Link |
|---|---|
| GitHub | [github.com/lhlizdabezt](https://github.com/lhlizdabezt) |
| LinkedIn | [linkedin.com/in/lhlizdabezt](https://www.linkedin.com/in/lhlizdabezt) |
| Work email | [luonghailong.work@gmail.com](mailto:luonghailong.work@gmail.com) |
| Phone | [+84 988 114 708](tel:+84988114708) |
| Facebook | [facebook.com/wageseadrake](https://www.facebook.com/wageseadrake) |
| Instagram | [instagram.com/lhlizdabezt](https://www.instagram.com/lhlizdabezt) |
| YouTube | [youtube.com/@lhlizdabezt](https://www.youtube.com/@lhlizdabezt) |
| TikTok | [tiktok.com/@wageseadrake](https://www.tiktok.com/@wageseadrake) |
