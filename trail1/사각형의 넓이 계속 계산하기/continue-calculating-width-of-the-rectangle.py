while True:
    width, height, character = input().split()
    width,height=int(width),int(height)
    
    if character == 'C':
        print(width*height)
        break
    else:
        print(width*height)
        continue

