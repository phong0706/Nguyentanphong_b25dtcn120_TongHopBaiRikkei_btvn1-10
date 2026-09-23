import logging

logging.basicConfig(
    level = logging.debug
)
def divide(first, second):
    result = first / second
    
logging.debug('In ra khi đang fix')
logging.info('In ra thông tin khi đang chạy')
logging.warning('In ra khi có cảnh báo')
logging.error('In ra khi có lỗi')
logging.critical('In ra khi có tình huống nghiêm trọng')