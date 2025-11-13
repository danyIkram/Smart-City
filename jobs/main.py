import os
from confluent_kafka import SerializingProducer
import simplejson as json

RABAT_COORDINATES = {"latitude": 34.020882,"longitude": -6.841650}
CASABLANCA_COORDINATES = {"latitude": 33.573110,"longitude": -7.589843}

LATITUDE_INCREMENT = (RABAT_COORDINATES['latitude'] - CASABLANCA_COORDINATES['latitude']) / 100
LONGITUDE_INCREMENT = (RABAT_COORDINATES['longitude'] - CASABLANCA_COORDINATES['longitude']) / 100


