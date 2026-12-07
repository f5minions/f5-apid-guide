# Sphinx configuration for the F5 API Security Local Edition guide.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

from datetime import date

# -- Project information -----------------------------------------------------
project = "F5 API Security Local Edition 가이드"
author = "F5 APID Guide Contributors"  # 작성자/팀 이름으로 변경
copyright = f"{date.today().year}, {author}"
release = "1.0"
version = release

# -- General configuration ---------------------------------------------------
extensions = [
    "myst_parser",          # Markdown(MyST) 소스 사용
    "sphinx_copybutton",    # 코드 블록 복사 버튼
]

source_suffix = {
    ".md": "markdown",
    ".rst": "restructuredtext",
}

root_doc = "index"
language = "ko"

# 특정 FAQ를 빌드에서 제외하려면 여기에 추가 (예: "faq/q23.md")
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]

# -- MyST --------------------------------------------------------------------
myst_enable_extensions = [
    "colon_fence",   # ::: 형태의 directive
    "deflist",
    "attrs_inline",
    "attrs_block",
    "fieldlist",
]
myst_heading_anchors = 3

# sphinx-copybutton: 프롬프트 기호는 복사하지 않음
copybutton_prompt_text = r"\$ |# "
copybutton_prompt_is_regexp = True

# -- HTML output -------------------------------------------------------------
html_theme = "sphinx_rtd_theme"
html_title = project
html_static_path = ["_static"]
html_css_files = ["css/custom.css"]
html_show_sourcelink = False

html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
    "sticky_navigation": True,
    "titles_only": False,
    "style_external_links": True,
}

# GitHub 연동 시 "Edit on GitHub" 링크 (저장소 정보로 변경)
html_context = {
    "display_github": True,
    "github_user": "YOUR_GITHUB_ID",
    "github_repo": "f5-apid-guide",
    "github_version": "main",
    "conf_py_path": "/docs/",
}
