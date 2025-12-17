#two dimensional array
def station_codes():
    station = [["Warrington Bank Quay" ,"WBQ"],
               ["Warrington Central" ,"WAC"],
               ["Warwick", "WRW"],
               ["Warwick Parkway" ,"WRP"],
               ["Water Orton" ,"WTO"],
               ["Waterbeach", "WBC"]]

    for i in range (0, 6):
        print(station[i][1])


    found = False
    code = input("Please enter the station code: ").upper()
    for i in range(0, 6):
        
            if code == station[i][1]:
                print("Station name is: ", station[i][0])
                found = True
                break

    if not found:
        print("Station code is not in list.")



def airport_codes():
    airport = [["BCN" ,"Barcelona Airport"],
               ["DUB" ,"Dublin"],
               ["LIS" ,"Lisbon"],
               ["LHR" ,"London Heathrow"],
               ["CDG" ,"Paris, Charles De Gaulie"],
               ["PRG" ,"Prague"],
               ["RKV" ,"Reykjavik"],
               ["FCO" ,"Rome, Fiumicino"]]


    for i in range(0, 8):
        print(airport[i][0])


    found = False
    code = input("Please input an aiport code: ").upper()


    for i in range(0, 8):
        if code == airport[i][0]:
            print("Airport name is: ", airport[i][1])
            found = True
            break
        
    if not found:
        print("Airport code is not in the list")


def player_scores():
    score = [["1" ,"45"],
              ["2" ,"30"],
              ["2" ,"46"],
              ["1" ,"31"],
              ["1" ,"10"],
              ["1" ,"32"],
              ["2" ,"2"]]

    green_sum = 0
    red_sum = 0

    print(score)


    for i in range(len(score)):
       if score[i][0] == "2":
            green_sum += int(score[i][1])


    print("Green team score: ", green_sum)

    for i in range(len(score)):
        if score[i][0] == "1":
            red_sum += int(score[i][1])

    print("Red team score: ", red_sum)




def diy():
   purchases = [["Matt Pink Paint", "Decorating", 6.99],
    ["Floral Wallpaper", "Decorating", 7.99],
    ["Magnolia Gloss Paint", "Decorating", 5.49],
    ["Weed Killer", "Gardening", 2.99],
    ["Picture Frame", "Decorating", 8.99],
    ["Plug Socket", "Electrics", 6.99],
    ["Doorbell", "Electrics", 15.99],
    ["Matt White Paint", "Decorating", 4.99],
    ["Tiles", "Decorating", 19.99],
    ["Grass Seed", "Gardening", 1.99],
    ["Lawn Mower", "Gardening", 129.99]]
pass

        

          






















    
