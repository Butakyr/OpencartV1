import configparser
import os

#create object (config) from RawConfigParser
config = configparser.RawConfigParser()
#then call read method that reads config.ini  file
config.read(os.path.abspath(os.curdir)+'\\configurations\\config.ini')


class ReadConfig():
    @staticmethod
    def getApplicationURL():
        #gets information from config.ini and stores in url var
        url=(config.get('commonInfo', 'baseURL'))
        return url

    @staticmethod
    def getUseremail():
        username=(config.get('commonInfo', 'email'))
        return username

    @staticmethod
    def getPassword():
        password=(config.get('commonInfo', 'password'))
        return password


#Testing above methods - optional Code
#print(ReadConfig.getApplicationURL())
#print(ReadConfig.getUseremail())



