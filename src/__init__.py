# نظام الصيانة التنبؤية لتوربين GE Frame 9E
# GE Frame 9E Gas Turbine - Predictive Maintenance System

from .generate_data import generate_frame9e_data, FRAME_9E_SPECS
from .prediction_model import Frame9EPredictor

__version__ = '1.0.0'
__author__ = 'GE Frame 9E AI Team'
__turbine_model__ = 'GE Frame 9E'
