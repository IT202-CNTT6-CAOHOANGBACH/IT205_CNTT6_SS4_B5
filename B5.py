lucky = int(input('Nhap so may man'));
MAX_CHANGE = 5;

for i in range(1,MAX_CHANGE+1):
    input_lucky = int(input('Nhap so may man'))

    
    if(input_lucky == lucky):
        print('ban da nhap dung');
        break;
    else:
        if(input_lucky < lucky):
            print('nhap so lon hon')
        elif(input_lucky > lucky):
            print('nhap so be hon')
    
    if(MAX_CHANGE == i):
        print('Ban het luot nhap')
        break;