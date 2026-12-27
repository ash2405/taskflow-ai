from contextvars import ContextVar  # Async/request-safe context storage ke liye ContextVar import
from pathlib import Path  # Cross-platform file aur folder paths handle karne ke liye Path import
import sys  # Standard output (stdout) sink ke liye sys import
from loguru import logger  # Main structured logging instance import

# Har request ka unique ID store karne ke liye ContextVar; default "-" jab koi ID set na ho
request_id_ctx: ContextVar[str] = ContextVar("request_id", default="-")


# Loguru patcher function jo har log record ko modify karega
# Har log record banne se pehle record["extra"]["request_id"] mein current context ka request_id daal deta hai.
def _inject_request_id(record: dict) -> None:  
    # Current task/request ka request_id extra dict mein daal do
    record["extra"]["request_id"] = request_id_ctx.get()  


    # App logging initialize karne ka function
def setup_logging(log_level: str = "INFO", log_dir: str = "logs") -> None: 
    # Log directory banao; missing parent folders aur existing dir allow karo
    Path(log_dir).mkdir(parents=True, exist_ok=True)  
    # Loguru ka default stderr handler hatao taaki duplicate logs na aayein
    logger.remove()  
    # Har log event par _inject_request_id hook attach karo
    logger.configure(patcher=_inject_request_id)  

        # Multi-line log format string define karo
    fmt = (  
         "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | " # log time
        "<level>{level: <8}</level> | " # level
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | " # module name, line number and function
        "<level>{message}</level>" # logger.info("Server Started")
               
    )
    # Console (stdout) sink add karo (thread/process-safe queue ke saath)
    logger.add(sys.stdout, level=log_level.upper(), format=fmt, enqueue=True)  
        # File sink add karo
    logger.add(  
        # Log file ka path: <log_dir>/app.log
        Path(log_dir) / "app.log",  
        # Configured log level ko uppercase mein apply karo
        level=log_level.upper(),  
        # Upar defined same log format use karo
        format=fmt,  
        # File 10 MB ki hote hi nayi file mein rotate karo
        rotation="10 MB",  
        # 14 din se purani log files auto-delete karo
        retention="14 days",  
        # Rotated purani logs ko .gz mein compress karo
        compression="gz",  
        # Concurrent writes ke liye queue-based logging enable karo
        enqueue=True,  
    )
