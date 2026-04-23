from fastapi import APIRouter

router = APIRouter()

@router.get("/debug-grades")
def debug_grades():
    edupage = self.authenticate()  # or however your service gets auth
    grades = edupage.get_grades()

    out = []

    for i, g in enumerate(grades):
        out.append({
            "index": i,
            "title": getattr(g, "title", None),
            "subject_name": getattr(g, "subject_name", None),
            "grade_n": getattr(g, "grade_n", None),
            "percent": getattr(g, "percent", None),
            "max_points": getattr(g, "max_points", None),
            "date_time": str(getattr(g, "date_time", None)),
            "type_grade_n": str(type(getattr(g, "grade_n", None))),
            "type_percent": str(type(getattr(g, "percent", None))),
        })

    return out