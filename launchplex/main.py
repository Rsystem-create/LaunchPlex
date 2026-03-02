import pad

if __name__ == "__main__":
    try:
        mypad = pad.Pad()
        mypad.run()
    except KeyboardInterrupt:
        print("Exiting...")