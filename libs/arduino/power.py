"""Power management and sleep mode helpers for Arduino."""

from types import SimpleNamespace
from . import headers


def Sleep():
    """Create a sleep mode builder.
    
    Example:
        setup.add_snippet(sleep.Sleep().enable())
        loop.add_snippet(sleep.Sleep().mode("SLEEP_MODE_PWR_DOWN"))
    """
    headers.add('avr/sleep.h')
    headers.add('avr/power.h')
    snippet = [""]

    def enable():
        """Enable sleep mode."""
        snippet[0] += "sleep_enable();\n"
        return ns

    def disable():
        """Disable sleep mode."""
        snippet[0] += "sleep_disable();\n"
        return ns

    def mode(sleep_mode):
        """Set sleep mode.
        
        Args:
            sleep_mode: Sleep mode constant
                SLEEP_MODE_IDLE - Lightest sleep
                SLEEP_MODE_ADC - ADC Noise Reduction
                SLEEP_MODE_PWR_SAVE - Power Save
                SLEEP_MODE_STANDBY - Standby
                SLEEP_MODE_PWR_DOWN - Deepest sleep
        """
        snippet[0] += f"set_sleep_mode({sleep_mode});\n"
        return ns

    def now():
        """Enter sleep mode now."""
        snippet[0] += "sleep_mode();\n"
        return ns

    def cpu():
        """Enter CPU sleep."""
        snippet[0] += "sleep_cpu();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(enable=enable, disable=disable, mode=mode, 
                        now=now, cpu=cpu, ret=ret)
    return ns


def Power():
    """Create a power management builder for disabling peripherals.
    
    Example:
        setup.add_snippet(power.Power().adc_disable())
    """
    headers.add('avr/power.h')
    snippet = [""]

    def adc_disable():
        """Disable ADC to save power."""
        snippet[0] += "power_adc_disable();\n"
        return ns

    def adc_enable():
        """Enable ADC."""
        snippet[0] += "power_adc_enable();\n"
        return ns

    def spi_disable():
        snippet[0] += "power_spi_disable();\n"
        return ns

    def spi_enable():
        snippet[0] += "power_spi_enable();\n"
        return ns

    def twi_disable():
        """Disable I2C/TWI."""
        snippet[0] += "power_twi_disable();\n"
        return ns

    def twi_enable():
        snippet[0] += "power_twi_enable();\n"
        return ns

    def timer0_disable():
        snippet[0] += "power_timer0_disable();\n"
        return ns

    def timer0_enable():
        snippet[0] += "power_timer0_enable();\n"
        return ns

    def timer1_disable():
        snippet[0] += "power_timer1_disable();\n"
        return ns

    def timer1_enable():
        snippet[0] += "power_timer1_enable();\n"
        return ns

    def timer2_disable():
        snippet[0] += "power_timer2_disable();\n"
        return ns

    def timer2_enable():
        snippet[0] += "power_timer2_enable();\n"
        return ns

    def usart_disable():
        snippet[0] += "power_usart0_disable();\n"
        return ns

    def usart_enable():
        snippet[0] += "power_usart0_enable();\n"
        return ns

    def all_disable():
        """Disable all peripherals."""
        snippet[0] += "power_all_disable();\n"
        return ns

    def all_enable():
        """Enable all peripherals."""
        snippet[0] += "power_all_enable();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(adc_disable=adc_disable, adc_enable=adc_enable,
                        spi_disable=spi_disable, spi_enable=spi_enable,
                        twi_disable=twi_disable, twi_enable=twi_enable,
                        timer0_disable=timer0_disable, timer0_enable=timer0_enable,
                        timer1_disable=timer1_disable, timer1_enable=timer1_enable,
                        timer2_disable=timer2_disable, timer2_enable=timer2_enable,
                        usart_disable=usart_disable, usart_enable=usart_enable,
                        all_disable=all_disable, all_enable=all_enable, ret=ret)
    return ns
