
from pathlib import Path
import shutil
import tempfile

from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel

from app.analyzer import scan_repository, analyze_python_file


app = FastAPI()


class ReviewRequest(BaseModel):
    path: str


@app.get("/")
def home():
    return {
        "message": "AI Code Reviewer API is running"
    }


@app.post("/review")
def review(request: ReviewRequest):
    path = Path(request.path)

    if not path.exists():
        raise HTTPException(
            status_code=400,
            detail="The specified path does not exist."
        )

    if not path.is_dir():
        raise HTTPException(
            status_code=400,
            detail="The specified path is not a directory."
        )

    return scan_repository(request.path)


@app.post("/review-file")
def review_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file was provided."
        )

    if not file.filename.lower().endswith(".py"):
        raise HTTPException(
            status_code=400,
            detail="Only Python (.py) files are supported."
        )

    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / Path(file.filename).name

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        try:
            result = analyze_python_file(file_path)

        except SyntaxError as error:
            raise HTTPException(
                status_code=400,
                detail={
                    "message": "The uploaded Python file contains invalid syntax.",
                    "line": error.lineno,
                    "column": error.offset
                }
            )

        result["file"] = Path(file.filename).name

        return result
