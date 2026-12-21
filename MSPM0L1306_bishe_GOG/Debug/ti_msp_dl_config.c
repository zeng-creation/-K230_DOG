/*
 * Copyright (c) 2023, Texas Instruments Incorporated
 * All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions
 * are met:
 *
 * *  Redistributions of source code must retain the above copyright
 *    notice, this list of conditions and the following disclaimer.
 *
 * *  Redistributions in binary form must reproduce the above copyright
 *    notice, this list of conditions and the following disclaimer in the
 *    documentation and/or other materials provided with the distribution.
 *
 * *  Neither the name of Texas Instruments Incorporated nor the names of
 *    its contributors may be used to endorse or promote products derived
 *    from this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
 * AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO,
 * THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
 * PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR
 * CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
 * EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
 * PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS;
 * OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
 * WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR
 * OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE,
 * EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
 */

/*
 *  ============ ti_msp_dl_config.c =============
 *  Configured MSPM0 DriverLib module definitions
 *
 *  DO NOT EDIT - This file is generated for the MSPM0L130X
 *  by the SysConfig tool.
 */

#include "ti_msp_dl_config.h"

/*
 *  ======== SYSCFG_DL_init ========
 *  Perform any initialization needed before using any board APIs
 */
SYSCONFIG_WEAK void SYSCFG_DL_init(void)
{
    SYSCFG_DL_initPower();
    SYSCFG_DL_GPIO_init();
    /* Module-Specific Initializations*/
    SYSCFG_DL_SYSCTL_init();
    SYSCFG_DL_PWM_MOT1_MOT2_init();
    SYSCFG_DL_PWM_MOT3_MOT4_init();
    SYSCFG_DL_PWM_YuTai_init();
    SYSCFG_DL_AHT20_init();
    SYSCFG_DL_k230_I2C1_init();
    SYSCFG_DL_SU_03T_init();
    SYSCFG_DL_USB_WIFI_init();
    SYSCFG_DL_OLED_init();
}

SYSCONFIG_WEAK void SYSCFG_DL_initPower(void)
{
    DL_GPIO_reset(GPIOA);
    DL_TimerG_reset(PWM_MOT1_MOT2_INST);
    DL_TimerG_reset(PWM_MOT3_MOT4_INST);
    DL_TimerG_reset(PWM_YuTai_INST);
    DL_I2C_reset(AHT20_INST);
    DL_I2C_reset(k230_I2C1_INST);
    DL_UART_Main_reset(SU_03T_INST);
    DL_UART_Main_reset(USB_WIFI_INST);
    DL_SPI_reset(OLED_INST);

    DL_GPIO_enablePower(GPIOA);
    DL_TimerG_enablePower(PWM_MOT1_MOT2_INST);
    DL_TimerG_enablePower(PWM_MOT3_MOT4_INST);
    DL_TimerG_enablePower(PWM_YuTai_INST);
    DL_I2C_enablePower(AHT20_INST);
    DL_I2C_enablePower(k230_I2C1_INST);
    DL_UART_Main_enablePower(SU_03T_INST);
    DL_UART_Main_enablePower(USB_WIFI_INST);
    DL_SPI_enablePower(OLED_INST);
    delay_cycles(POWER_STARTUP_DELAY);
}

SYSCONFIG_WEAK void SYSCFG_DL_GPIO_init(void)
{

    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_MOT1_MOT2_C0_IOMUX,GPIO_PWM_MOT1_MOT2_C0_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_MOT1_MOT2_C0_PORT, GPIO_PWM_MOT1_MOT2_C0_PIN);
    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_MOT1_MOT2_C1_IOMUX,GPIO_PWM_MOT1_MOT2_C1_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_MOT1_MOT2_C1_PORT, GPIO_PWM_MOT1_MOT2_C1_PIN);
    
	DL_GPIO_initPeripheralOutputFunctionFeatures(
		 GPIO_PWM_MOT1_MOT2_C0_IOMUX, GPIO_PWM_MOT1_MOT2_C0_IOMUX_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_PULL_UP,
		 DL_GPIO_DRIVE_STRENGTH_LOW, DL_GPIO_HIZ_DISABLE);
	DL_GPIO_initPeripheralOutputFunctionFeatures(
		 GPIO_PWM_MOT1_MOT2_C1_IOMUX, GPIO_PWM_MOT1_MOT2_C1_IOMUX_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_PULL_UP,
		 DL_GPIO_DRIVE_STRENGTH_LOW, DL_GPIO_HIZ_DISABLE);
    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_MOT3_MOT4_C0_IOMUX,GPIO_PWM_MOT3_MOT4_C0_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_MOT3_MOT4_C0_PORT, GPIO_PWM_MOT3_MOT4_C0_PIN);
    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_MOT3_MOT4_C1_IOMUX,GPIO_PWM_MOT3_MOT4_C1_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_MOT3_MOT4_C1_PORT, GPIO_PWM_MOT3_MOT4_C1_PIN);
    
	DL_GPIO_initPeripheralOutputFunction(
		 GPIO_PWM_MOT3_MOT4_C0_IOMUX, GPIO_PWM_MOT3_MOT4_C0_IOMUX_FUNC);
	DL_GPIO_initPeripheralOutputFunction(
		 GPIO_PWM_MOT3_MOT4_C1_IOMUX, GPIO_PWM_MOT3_MOT4_C1_IOMUX_FUNC);
    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_YuTai_C0_IOMUX,GPIO_PWM_YuTai_C0_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_YuTai_C0_PORT, GPIO_PWM_YuTai_C0_PIN);
    DL_GPIO_initPeripheralOutputFunction(GPIO_PWM_YuTai_C1_IOMUX,GPIO_PWM_YuTai_C1_IOMUX_FUNC);
    DL_GPIO_enableOutput(GPIO_PWM_YuTai_C1_PORT, GPIO_PWM_YuTai_C1_PIN);
    
	DL_GPIO_initPeripheralOutputFunction(
		 GPIO_PWM_YuTai_C1_IOMUX, GPIO_PWM_YuTai_C1_IOMUX_FUNC);

    
	DL_GPIO_initPeripheralInputFunctionFeatures(
		 GPIO_AHT20_IOMUX_SDA, GPIO_AHT20_IOMUX_SDA_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_NONE,
		 DL_GPIO_HYSTERESIS_DISABLE, DL_GPIO_WAKEUP_DISABLE);
	DL_GPIO_initPeripheralInputFunctionFeatures(
		 GPIO_AHT20_IOMUX_SCL, GPIO_AHT20_IOMUX_SCL_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_NONE,
		 DL_GPIO_HYSTERESIS_DISABLE, DL_GPIO_WAKEUP_DISABLE);
    DL_GPIO_enableHiZ(GPIO_AHT20_IOMUX_SDA);
    DL_GPIO_enableHiZ(GPIO_AHT20_IOMUX_SCL);
    
	DL_GPIO_initPeripheralInputFunctionFeatures(
		 GPIO_k230_I2C1_IOMUX_SDA, GPIO_k230_I2C1_IOMUX_SDA_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_NONE,
		 DL_GPIO_HYSTERESIS_DISABLE, DL_GPIO_WAKEUP_DISABLE);
	DL_GPIO_initPeripheralInputFunctionFeatures(
		 GPIO_k230_I2C1_IOMUX_SCL, GPIO_k230_I2C1_IOMUX_SCL_FUNC,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_NONE,
		 DL_GPIO_HYSTERESIS_DISABLE, DL_GPIO_WAKEUP_DISABLE);
    DL_GPIO_enableHiZ(GPIO_k230_I2C1_IOMUX_SDA);
    DL_GPIO_enableHiZ(GPIO_k230_I2C1_IOMUX_SCL);

    DL_GPIO_initPeripheralOutputFunction(
        GPIO_SU_03T_IOMUX_TX, GPIO_SU_03T_IOMUX_TX_FUNC);
    DL_GPIO_initPeripheralInputFunction(
        GPIO_SU_03T_IOMUX_RX, GPIO_SU_03T_IOMUX_RX_FUNC);
    DL_GPIO_initPeripheralOutputFunction(
        GPIO_USB_WIFI_IOMUX_TX, GPIO_USB_WIFI_IOMUX_TX_FUNC);
    DL_GPIO_initPeripheralInputFunction(
        GPIO_USB_WIFI_IOMUX_RX, GPIO_USB_WIFI_IOMUX_RX_FUNC);

    DL_GPIO_initPeripheralOutputFunction(
        GPIO_OLED_IOMUX_SCLK, GPIO_OLED_IOMUX_SCLK_FUNC);
    DL_GPIO_initPeripheralOutputFunction(
        GPIO_OLED_IOMUX_PICO, GPIO_OLED_IOMUX_PICO_FUNC);
    DL_GPIO_initPeripheralOutputFunction(
        GPIO_OLED_IOMUX_CS0, GPIO_OLED_IOMUX_CS0_FUNC);

    DL_GPIO_initDigitalOutput(AI_EN_AI_EN01_IOMUX);

    DL_GPIO_initDigitalOutputFeatures(OLED_GPIO_OLED_DC_IOMUX,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_PULL_UP,
		 DL_GPIO_DRIVE_STRENGTH_LOW, DL_GPIO_HIZ_DISABLE);

    DL_GPIO_initDigitalOutputFeatures(OLED_GPIO_OLED_RES_IOMUX,
		 DL_GPIO_INVERSION_DISABLE, DL_GPIO_RESISTOR_PULL_UP,
		 DL_GPIO_DRIVE_STRENGTH_LOW, DL_GPIO_HIZ_DISABLE);

    DL_GPIO_clearPins(GPIOA, AI_EN_AI_EN01_PIN |
		OLED_GPIO_OLED_DC_PIN |
		OLED_GPIO_OLED_RES_PIN);
    DL_GPIO_enableOutput(GPIOA, AI_EN_AI_EN01_PIN |
		OLED_GPIO_OLED_DC_PIN |
		OLED_GPIO_OLED_RES_PIN);

}


SYSCONFIG_WEAK void SYSCFG_DL_SYSCTL_init(void)
{

	//Low Power Mode is configured to be SLEEP0
    DL_SYSCTL_setBORThreshold(DL_SYSCTL_BOR_THRESHOLD_LEVEL_0);

    DL_SYSCTL_setSYSOSCFreq(DL_SYSCTL_SYSOSC_FREQ_BASE);
    DL_SYSCTL_setMCLKDivider(DL_SYSCTL_MCLK_DIVIDER_DISABLE);

}


/*
 * Timer clock configuration to be sourced by  / 1 (32000000 Hz)
 * timerClkFreq = (timerClkSrc / (timerClkDivRatio * (timerClkPrescale + 1)))
 *   32000000 Hz = 32000000 Hz / (1 * (0 + 1))
 */
static const DL_TimerG_ClockConfig gPWM_MOT1_MOT2ClockConfig = {
    .clockSel = DL_TIMER_CLOCK_BUSCLK,
    .divideRatio = DL_TIMER_CLOCK_DIVIDE_1,
    .prescale = 0U
};

static const DL_TimerG_PWMConfig gPWM_MOT1_MOT2Config = {
    .pwmMode = DL_TIMER_PWM_MODE_EDGE_ALIGN,
    .period = 1000,
    .isTimerWithFourCC = false,
    .startTimer = DL_TIMER_STOP,
};

SYSCONFIG_WEAK void SYSCFG_DL_PWM_MOT1_MOT2_init(void) {

    DL_TimerG_setClockConfig(
        PWM_MOT1_MOT2_INST, (DL_TimerG_ClockConfig *) &gPWM_MOT1_MOT2ClockConfig);

    DL_TimerG_initPWMMode(
        PWM_MOT1_MOT2_INST, (DL_TimerG_PWMConfig *) &gPWM_MOT1_MOT2Config);

    // Set Counter control to the smallest CC index being used
    DL_TimerG_setCounterControl(PWM_MOT1_MOT2_INST,DL_TIMER_CZC_CCCTL0_ZCOND,DL_TIMER_CAC_CCCTL0_ACOND,DL_TIMER_CLC_CCCTL0_LCOND);

    DL_TimerG_setCaptureCompareOutCtl(PWM_MOT1_MOT2_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_0_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_MOT1_MOT2_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_0_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_MOT1_MOT2_INST, 1000, DL_TIMER_CC_0_INDEX);

    DL_TimerG_setCaptureCompareOutCtl(PWM_MOT1_MOT2_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_1_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_MOT1_MOT2_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_1_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_MOT1_MOT2_INST, 1000, DL_TIMER_CC_1_INDEX);

    DL_TimerG_enableClock(PWM_MOT1_MOT2_INST);


    
    DL_TimerG_setCCPDirection(PWM_MOT1_MOT2_INST , DL_TIMER_CC0_OUTPUT | DL_TIMER_CC1_OUTPUT );


}
/*
 * Timer clock configuration to be sourced by  / 1 (32000000 Hz)
 * timerClkFreq = (timerClkSrc / (timerClkDivRatio * (timerClkPrescale + 1)))
 *   32000000 Hz = 32000000 Hz / (1 * (0 + 1))
 */
static const DL_TimerG_ClockConfig gPWM_MOT3_MOT4ClockConfig = {
    .clockSel = DL_TIMER_CLOCK_BUSCLK,
    .divideRatio = DL_TIMER_CLOCK_DIVIDE_1,
    .prescale = 0U
};

static const DL_TimerG_PWMConfig gPWM_MOT3_MOT4Config = {
    .pwmMode = DL_TIMER_PWM_MODE_EDGE_ALIGN,
    .period = 1000,
    .isTimerWithFourCC = false,
    .startTimer = DL_TIMER_STOP,
};

SYSCONFIG_WEAK void SYSCFG_DL_PWM_MOT3_MOT4_init(void) {

    DL_TimerG_setClockConfig(
        PWM_MOT3_MOT4_INST, (DL_TimerG_ClockConfig *) &gPWM_MOT3_MOT4ClockConfig);

    DL_TimerG_initPWMMode(
        PWM_MOT3_MOT4_INST, (DL_TimerG_PWMConfig *) &gPWM_MOT3_MOT4Config);

    // Set Counter control to the smallest CC index being used
    DL_TimerG_setCounterControl(PWM_MOT3_MOT4_INST,DL_TIMER_CZC_CCCTL0_ZCOND,DL_TIMER_CAC_CCCTL0_ACOND,DL_TIMER_CLC_CCCTL0_LCOND);

    DL_TimerG_setCaptureCompareOutCtl(PWM_MOT3_MOT4_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_0_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_MOT3_MOT4_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_0_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_MOT3_MOT4_INST, 1000, DL_TIMER_CC_0_INDEX);

    DL_TimerG_setCaptureCompareOutCtl(PWM_MOT3_MOT4_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_1_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_MOT3_MOT4_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_1_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_MOT3_MOT4_INST, 1000, DL_TIMER_CC_1_INDEX);

    DL_TimerG_enableClock(PWM_MOT3_MOT4_INST);


    
    DL_TimerG_setCCPDirection(PWM_MOT3_MOT4_INST , DL_TIMER_CC0_OUTPUT | DL_TIMER_CC1_OUTPUT );


}
/*
 * Timer clock configuration to be sourced by  / 1 (32000000 Hz)
 * timerClkFreq = (timerClkSrc / (timerClkDivRatio * (timerClkPrescale + 1)))
 *   32000000 Hz = 32000000 Hz / (1 * (0 + 1))
 */
static const DL_TimerG_ClockConfig gPWM_YuTaiClockConfig = {
    .clockSel = DL_TIMER_CLOCK_BUSCLK,
    .divideRatio = DL_TIMER_CLOCK_DIVIDE_1,
    .prescale = 0U
};

static const DL_TimerG_PWMConfig gPWM_YuTaiConfig = {
    .pwmMode = DL_TIMER_PWM_MODE_EDGE_ALIGN,
    .period = 1000,
    .isTimerWithFourCC = false,
    .startTimer = DL_TIMER_STOP,
};

SYSCONFIG_WEAK void SYSCFG_DL_PWM_YuTai_init(void) {

    DL_TimerG_setClockConfig(
        PWM_YuTai_INST, (DL_TimerG_ClockConfig *) &gPWM_YuTaiClockConfig);

    DL_TimerG_initPWMMode(
        PWM_YuTai_INST, (DL_TimerG_PWMConfig *) &gPWM_YuTaiConfig);

    // Set Counter control to the smallest CC index being used
    DL_TimerG_setCounterControl(PWM_YuTai_INST,DL_TIMER_CZC_CCCTL0_ZCOND,DL_TIMER_CAC_CCCTL0_ACOND,DL_TIMER_CLC_CCCTL0_LCOND);

    DL_TimerG_setCaptureCompareOutCtl(PWM_YuTai_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_0_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_YuTai_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_0_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_YuTai_INST, 1000, DL_TIMER_CC_0_INDEX);

    DL_TimerG_setCaptureCompareOutCtl(PWM_YuTai_INST, DL_TIMER_CC_OCTL_INIT_VAL_LOW,
		DL_TIMER_CC_OCTL_INV_OUT_DISABLED, DL_TIMER_CC_OCTL_SRC_FUNCVAL,
		DL_TIMERG_CAPTURE_COMPARE_1_INDEX);

    DL_TimerG_setCaptCompUpdateMethod(PWM_YuTai_INST, DL_TIMER_CC_UPDATE_METHOD_IMMEDIATE, DL_TIMERG_CAPTURE_COMPARE_1_INDEX);
    DL_TimerG_setCaptureCompareValue(PWM_YuTai_INST, 1000, DL_TIMER_CC_1_INDEX);

    DL_TimerG_enableClock(PWM_YuTai_INST);


    
    DL_TimerG_setCCPDirection(PWM_YuTai_INST , DL_TIMER_CC0_OUTPUT | DL_TIMER_CC1_OUTPUT );


}


static const DL_I2C_ClockConfig gAHT20ClockConfig = {
    .clockSel = DL_I2C_CLOCK_BUSCLK,
    .divideRatio = DL_I2C_CLOCK_DIVIDE_1,
};

SYSCONFIG_WEAK void SYSCFG_DL_AHT20_init(void) {

    DL_I2C_setClockConfig(AHT20_INST,
        (DL_I2C_ClockConfig *) &gAHT20ClockConfig);
    DL_I2C_setAnalogGlitchFilterPulseWidth(AHT20_INST,
        DL_I2C_ANALOG_GLITCH_FILTER_WIDTH_50NS);
    DL_I2C_enableAnalogGlitchFilter(AHT20_INST);

    /* Configure Controller Mode */
    DL_I2C_resetControllerTransfer(AHT20_INST);
    /* Set frequency to 100000 Hz*/
    DL_I2C_setTimerPeriod(AHT20_INST, 31);
    DL_I2C_setControllerTXFIFOThreshold(AHT20_INST, DL_I2C_TX_FIFO_LEVEL_EMPTY);
    DL_I2C_setControllerRXFIFOThreshold(AHT20_INST, DL_I2C_RX_FIFO_LEVEL_BYTES_1);
    DL_I2C_enableControllerClockStretching(AHT20_INST);

    /* Configure Interrupts */
    DL_I2C_enableInterrupt(AHT20_INST,
                           DL_I2C_INTERRUPT_CONTROLLER_NACK |
                           DL_I2C_INTERRUPT_CONTROLLER_RXFIFO_TRIGGER |
                           DL_I2C_INTERRUPT_CONTROLLER_START |
                           DL_I2C_INTERRUPT_CONTROLLER_STOP |
                           DL_I2C_INTERRUPT_CONTROLLER_TXFIFO_TRIGGER);


    /* Enable module */
    DL_I2C_enableController(AHT20_INST);


}
static const DL_I2C_ClockConfig gk230_I2C1ClockConfig = {
    .clockSel = DL_I2C_CLOCK_BUSCLK,
    .divideRatio = DL_I2C_CLOCK_DIVIDE_1,
};

SYSCONFIG_WEAK void SYSCFG_DL_k230_I2C1_init(void) {

    DL_I2C_setClockConfig(k230_I2C1_INST,
        (DL_I2C_ClockConfig *) &gk230_I2C1ClockConfig);
    DL_I2C_setAnalogGlitchFilterPulseWidth(k230_I2C1_INST,
        DL_I2C_ANALOG_GLITCH_FILTER_WIDTH_50NS);
    DL_I2C_enableAnalogGlitchFilter(k230_I2C1_INST);

    /* Configure Target Mode */
    DL_I2C_setTargetOwnAddress(k230_I2C1_INST, k230_I2C1_TARGET_OWN_ADDR);
    DL_I2C_setTargetTXFIFOThreshold(k230_I2C1_INST, DL_I2C_TX_FIFO_LEVEL_EMPTY);
    DL_I2C_setTargetRXFIFOThreshold(k230_I2C1_INST, DL_I2C_RX_FIFO_LEVEL_BYTES_1);

    DL_I2C_enableTargetClockStretching(k230_I2C1_INST);

    /* Workaround for errata I2C_ERR_04 */
    DL_I2C_disableTargetWakeup(k230_I2C1_INST);

    /* Enable module */
    DL_I2C_enableTarget(k230_I2C1_INST);


}

static const DL_UART_Main_ClockConfig gSU_03TClockConfig = {
    .clockSel    = DL_UART_MAIN_CLOCK_BUSCLK,
    .divideRatio = DL_UART_MAIN_CLOCK_DIVIDE_RATIO_1
};

static const DL_UART_Main_Config gSU_03TConfig = {
    .mode        = DL_UART_MAIN_MODE_NORMAL,
    .direction   = DL_UART_MAIN_DIRECTION_TX_RX,
    .flowControl = DL_UART_MAIN_FLOW_CONTROL_NONE,
    .parity      = DL_UART_MAIN_PARITY_NONE,
    .wordLength  = DL_UART_MAIN_WORD_LENGTH_8_BITS,
    .stopBits    = DL_UART_MAIN_STOP_BITS_ONE
};

SYSCONFIG_WEAK void SYSCFG_DL_SU_03T_init(void)
{
    DL_UART_Main_setClockConfig(SU_03T_INST, (DL_UART_Main_ClockConfig *) &gSU_03TClockConfig);

    DL_UART_Main_init(SU_03T_INST, (DL_UART_Main_Config *) &gSU_03TConfig);
    /*
     * Configure baud rate by setting oversampling and baud rate divisors.
     *  Target baud rate: 115200
     *  Actual baud rate: 115211.52
     */
    DL_UART_Main_setOversampling(SU_03T_INST, DL_UART_OVERSAMPLING_RATE_16X);
    DL_UART_Main_setBaudRateDivisor(SU_03T_INST, SU_03T_IBRD_32_MHZ_115200_BAUD, SU_03T_FBRD_32_MHZ_115200_BAUD);



    DL_UART_Main_enable(SU_03T_INST);
}
static const DL_UART_Main_ClockConfig gUSB_WIFIClockConfig = {
    .clockSel    = DL_UART_MAIN_CLOCK_BUSCLK,
    .divideRatio = DL_UART_MAIN_CLOCK_DIVIDE_RATIO_1
};

static const DL_UART_Main_Config gUSB_WIFIConfig = {
    .mode        = DL_UART_MAIN_MODE_NORMAL,
    .direction   = DL_UART_MAIN_DIRECTION_TX_RX,
    .flowControl = DL_UART_MAIN_FLOW_CONTROL_NONE,
    .parity      = DL_UART_MAIN_PARITY_NONE,
    .wordLength  = DL_UART_MAIN_WORD_LENGTH_8_BITS,
    .stopBits    = DL_UART_MAIN_STOP_BITS_ONE
};

SYSCONFIG_WEAK void SYSCFG_DL_USB_WIFI_init(void)
{
    DL_UART_Main_setClockConfig(USB_WIFI_INST, (DL_UART_Main_ClockConfig *) &gUSB_WIFIClockConfig);

    DL_UART_Main_init(USB_WIFI_INST, (DL_UART_Main_Config *) &gUSB_WIFIConfig);
    /*
     * Configure baud rate by setting oversampling and baud rate divisors.
     *  Target baud rate: 9600
     *  Actual baud rate: 9600.24
     */
    DL_UART_Main_setOversampling(USB_WIFI_INST, DL_UART_OVERSAMPLING_RATE_16X);
    DL_UART_Main_setBaudRateDivisor(USB_WIFI_INST, USB_WIFI_IBRD_32_MHZ_9600_BAUD, USB_WIFI_FBRD_32_MHZ_9600_BAUD);



    DL_UART_Main_enable(USB_WIFI_INST);
}

static const DL_SPI_Config gOLED_config = {
    .mode        = DL_SPI_MODE_CONTROLLER,
    .frameFormat = DL_SPI_FRAME_FORMAT_MOTO4_POL0_PHA0,
    .parity      = DL_SPI_PARITY_NONE,
    .dataSize    = DL_SPI_DATA_SIZE_8,
    .bitOrder    = DL_SPI_BIT_ORDER_MSB_FIRST,
    .chipSelectPin = DL_SPI_CHIP_SELECT_0,
};

static const DL_SPI_ClockConfig gOLED_clockConfig = {
    .clockSel    = DL_SPI_CLOCK_BUSCLK,
    .divideRatio = DL_SPI_CLOCK_DIVIDE_RATIO_1
};

SYSCONFIG_WEAK void SYSCFG_DL_OLED_init(void) {
    DL_SPI_setClockConfig(OLED_INST, (DL_SPI_ClockConfig *) &gOLED_clockConfig);

    DL_SPI_init(OLED_INST, (DL_SPI_Config *) &gOLED_config);

    /* Configure Controller mode */
    /*
     * Set the bit rate clock divider to generate the serial output clock
     *     outputBitRate = (spiInputClock) / ((1 + SCR) * 2)
     *     8000000 = (32000000)/((1 + 1) * 2)
     */
    DL_SPI_setBitRateSerialClockDivider(OLED_INST, 1);
    /* Set RX and TX FIFO threshold levels */
    DL_SPI_setFIFOThreshold(OLED_INST, DL_SPI_RX_FIFO_LEVEL_1_2_FULL, DL_SPI_TX_FIFO_LEVEL_1_2_EMPTY);

    /* Enable module */
    DL_SPI_enable(OLED_INST);
}

