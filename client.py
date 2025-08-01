import socket 

def main(): 
    host = "localhost" 
    port = 7000 

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: 
        s.connect((host,port)) 
        print("connected to server, type msg to send") 
        while True : 
            msg = input("> ")  
            if msg.lower() in ["exit","quit"]: 
                break 
            s.sendall(msg.encode('utf-8')) 

if __name__ == "__main__": 
    main()
