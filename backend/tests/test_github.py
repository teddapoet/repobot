from app.services.github import fetch_repo_files

if __name__ == "__main__":
    url = "https://github.com/Mark-Vu/fino-backend"
    files = fetch_repo_files(url)

    print(f"Final files: {files}")