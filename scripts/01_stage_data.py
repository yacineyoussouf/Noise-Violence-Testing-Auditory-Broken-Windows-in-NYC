from project8520.config import ProjectConfig
from project8520.preprocess import stage_all

VIOLENT_OFFENSES = [
    "ASSAULT 3 & RELATED OFFENSES",
    "FELONY ASSAULT",
    "ROBBERY",
    "MURDER & NON-NEGL. MANSLAUGHTER",
    "DANGEROUS WEAPONS",
]

def main():
    cfg = ProjectConfig()
    stage_all(
        cfg,
        noise_filename="311_Noise_Complaints_1924.csv",
        crime_filename="NYPD_Complaint_Data_Historic.csv",
        violent_offenses=VIOLENT_OFFENSES,
    )
    print("Staged data written to:", cfg.STAGED_DIR)

if __name__ == "__main__":
    main()
