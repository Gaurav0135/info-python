class Phone:
    
    def calling(self):
        print("Calling Feature Available")


class Smartphone(Phone):
    
    def internet(self):
        print("Internet Connected")


class AndroidPhone(Smartphone):
    
    def android_feature(self):
        print("Android Apps Supported")


a = AndroidPhone()

a.calling()
a.internet()
a.android_feature()