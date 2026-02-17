"""MPU6050 accelerometer/gyroscope sensor helper."""

from types import SimpleNamespace
from . import headers


def MPU6050(name='mpu'):
    """Create an MPU6050 sensor object.
    
    6-axis motion tracking device (3-axis gyroscope + 3-axis accelerometer)
    
    Example:
        setup.add_snippet(mpu.MPU6050("mpu").begin())
        loop.add_snippet(mpu.readAccel("ax", "ay", "az"))
    """
    headers.add('Wire.h')
    headers.add('MPU6050.h')
    snippet = [f"MPU6050 {name};\n"]

    def begin():
        snippet[0] += f"{name}.initialize();\n"
        return ns

    def testConnection(varname='connected'):
        snippet[0] += f"bool {varname} = {name}.testConnection();\n"
        return ns

    def readAccel(x_var='ax', y_var='ay', z_var='az'):
        """Read raw accelerometer values."""
        snippet[0] += (
            f"int16_t {x_var},{y_var},{z_var};\n"
            f"{name}.getAcceleration(&{x_var},&{y_var},&{z_var});\n"
        )
        return ns

    def readGyro(x_var='gx', y_var='gy', z_var='gz'):
        """Read raw gyroscope values."""
        snippet[0] += (
            f"int16_t {x_var},{y_var},{z_var};\n"
            f"{name}.getRotation(&{x_var},&{y_var},&{z_var});\n"
        )
        return ns

    def readMotion6(ax='ax', ay='ay', az='az', gx='gx', gy='gy', gz='gz'):
        """Read all 6 motion values at once."""
        snippet[0] += (
            f"int16_t {ax},{ay},{az},{gx},{gy},{gz};\n"
            f"{name}.getMotion6(&{ax},&{ay},&{az},&{gx},&{gy},&{gz});\n"
        )
        return ns

    def setAccelRange(range_val):
        """Set accelerometer range.
        
        Args:
            range_val: MPU6050_ACCEL_FS_2, _4, _8, or _16 (±2g, 4g, 8g, 16g)
        """
        snippet[0] += f"{name}.setFullScaleAccelRange({range_val});\n"
        return ns

    def setGyroRange(range_val):
        """Set gyroscope range.
        
        Args:
            range_val: MPU6050_GYRO_FS_250, _500, _1000, or _2000 (±250°/s, etc.)
        """
        snippet[0] += f"{name}.setFullScaleGyroRange({range_val});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, testConnection=testConnection,
                        readAccel=readAccel, readGyro=readGyro, readMotion6=readMotion6,
                        setAccelRange=setAccelRange, setGyroRange=setGyroRange, ret=ret)
    return ns
