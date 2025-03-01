import pandas as pd
from pymongo import MongoClient
from bson import ObjectId

def filter_jobs_xlsx(profile_id):
    """
    1) Connects to MongoDB and loads the user's profile from 'profiles' collection.
    2) Reads 'jobs.xlsx' (output of timesjobs.py).
    3) Filters rows based on city, role, and skills from the user's profile.
    4) Writes the filtered rows to 'filtered_jobs.xlsx'.
    """

    # 1) Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client['jobsnap']  # Adjust if your DB name is different
    profiles_collection = db['profiles']

    # 2) Fetch the user profile
    profile = profiles_collection.find_one({"_id": ObjectId(profile_id)})
    if not profile:
        raise ValueError("Profile not found in DB")

    # We'll assume user data is in profile["personal"] sub-document
    personal = profile.get("personal", {})
    user_city = personal.get("city", "").lower()
    user_role = personal.get("role", "").lower()
    user_skills = personal.get("skills", [])  # e.g. ["python", "django"]
    user_skills_set = set(skill.lower() for skill in user_skills)

    # 3) Read the 'jobs.xlsx' file from timesjobs.py
    df = pd.read_excel("jobs.xlsx")

    # 4) Define the filter logic
    def matches_user(row):
        row_city = str(row.get("Location", "")).lower()
        row_position = str(row.get("Position", "")).lower()
        row_skills_str = str(row.get("Skills", "")).lower()

        # Check city
        if user_city and user_city not in row_city:
            return False

        # Check role
        if user_role and user_role not in row_position:
            return False

        # Check skills
        if user_skills:
            row_skills_list = [skill.strip() for skill in row_skills_str.split(',')]
            row_skills_set = set(s.lower() for s in row_skills_list)
            # "any" approach: require at least one skill in common
            if not any(s in row_skills_set for s in user_skills_set):
                return False

        return True

    # Filter DataFrame
    filtered_df = df[df.apply(matches_user, axis=1)]

    # 5) Write the filtered results to 'filtered_jobs.xlsx'
    output_file = "filtered_jobs.xlsx"
    filtered_df.to_excel(output_file, index=False)
    print(f"Filtered Excel saved to '{output_file}' with {len(filtered_df)} rows.")

    return filtered_df  # Return DataFrame if needed

# -----------------------------------------
# Optional: run directly from the command line
# -----------------------------------------
if __name__ == "__main__":
    # Example usage: python filter_jobs.py
    # Then it will prompt for a profile_id
    import sys

    if len(sys.argv) < 2:
        print("Usage: python filter_jobs.py <profile_id>")
        sys.exit(1)

    profile_id = sys.argv[1]
    try:
        df_result = filter_jobs_xlsx(profile_id)
    except ValueError as e:
        print("Error:", e)
    except Exception as ex:
        print("Unexpected error:", ex)
