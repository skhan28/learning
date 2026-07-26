# Example for functions
def check_stats(name: str):
    return f"{name} is my friend"
# name1 = input("Input the name of user: ")
# results = check_stats(name1)
# print(results)

import argparse


# Practice for default value in  function
def dvalue(server: str, rebooted_time: int = 5):
    return f"{server} rebooted {rebooted_time} times"

def main():
    parser = argparse.ArgumentParser(description='This script accept the positional arguments and prints')
    parser.add_argument("--sname", type=str,default='dummy',help='pass  the server name as 1st argument')
    parser.add_argument("--rtime", type=int,default='3',help='How many time the server rebooted')
    arg = parser.parse_args()
    print(dvalue(arg.sname,arg.rtime))

if __name__ == "__main__":
    main()