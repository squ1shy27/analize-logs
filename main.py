from read_logs import *
if __name__ == "__main__":
    lst_lines_log = parsing_logs("logs/access_invalid.log")
    print(lst_to_dct(lst_lines_log))