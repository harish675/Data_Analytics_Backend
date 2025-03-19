
from src.main import CoreAM

core_am=CoreAM()
def main(our_data_file_path, competator_data_file_path):
    core_am.pipeline(our_data_file_path, competator_data_file_path)

if __name__=="__main__":
    our_data_file_path=r"/home/bharat/Pictures/b_clean_cola_data.xlsx"
    competator_data_file_path=r"/home/bharat/Pictures/b_clean_pepsi_data.xlsx"
    main(our_data_file_path, competator_data_file_path)
# print(2+4)