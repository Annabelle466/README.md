class Car:
    def __init__(self, make, model, mpg):
        #self is refering to the specific car instance
        self.make =  make
        self.model = model
        self.mpg = mpg

def main():
    car1 = Car("Toyota", "Prius", 35)
    car2 = Car("Subaru", "Outback", 32) 
    car3 = Car("Ford", "F150", 25) 

    parking_lot = [car1, car2, car3]

    total_mpg = car1.mpg + car2.mpg + car3.mpg
    #this function of the code adds all the mpg of the cars in the parking lot
    
    print(total_mpg)
    #prints out the total mpg of the car

if __name__ == '__main__':
    main() 
#calls back the function to print out the total mpg
