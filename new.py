from datetime import sleep

def useless(t: int):
    sleep(t)
    return


if __name__ == "__main__":
    useless(10)
    print("Done")