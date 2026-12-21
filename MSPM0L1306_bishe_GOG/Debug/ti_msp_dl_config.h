/*
 * Copyright (c) 2023, Texas Instruments Incorporated - http://www.ti.com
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
 *  ============ ti_msp_dl_config.h =============
 *  Configured MSPM0 DriverLib module declarations
 *
 *  DO NOT EDIT - This file is generated for the MSPM0L130X
 *  by the SysConfig tool.
 */
#ifndef ti_msp_dl_config_h
#define ti_msp_dl_config_h

#define CONFIG_MSPM0L130X
#define CONFIG_MSPM0L1306

#if defined(__ti_version__) || defined(__TI_COMPILER_VERSION__)
#define SYSCONFIG_WEAK __attribute__((weak))
#elif defined(__IAR_SYSTEMS_ICC__)
#define SYSCONFIG_WEAK __weak
#elif defined(__GNUC__)
#define SYSCONFIG_WEAK __attribute__((weak))
#endif

#include <ti/devices/msp/msp.h>
#include <ti/driverlib/driverlib.h>
#include <ti/driverlib/m0p/dl_core.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 *  ======== SYSCFG_DL_init ========
 *  Perform all required MSP DL initialization
 *
 *  This function should be called once at a point before any use of
 *  MSP DL.
 */


/* clang-format off */

#define POWER_STARTUP_DELAY                                                (16)


#define CPUCLK_FREQ                                                     32000000



/* Defines for PWM_MOT1_MOT2 */
#define PWM_MOT1_MOT2_INST                                                 TIMG0
#define PWM_MOT1_MOT2_INST_IRQHandler                           TIMG0_IRQHandler
#define PWM_MOT1_MOT2_INST_INT_IRQN                             (TIMG0_INT_IRQn)
#define PWM_MOT1_MOT2_INST_CLK_FREQ                                     32000000
/* GPIO defines for channel 0 */
#define GPIO_PWM_MOT1_MOT2_C0_PORT                                         GPIOA
#define GPIO_PWM_MOT1_MOT2_C0_PIN                                 DL_GPIO_PIN_16
#define GPIO_PWM_MOT1_MOT2_C0_IOMUX                              (IOMUX_PINCM17)
#define GPIO_PWM_MOT1_MOT2_C0_IOMUX_FUNC             IOMUX_PINCM17_PF_TIMG0_CCP0
#define GPIO_PWM_MOT1_MOT2_C0_IDX                            DL_TIMER_CC_0_INDEX
/* GPIO defines for channel 1 */
#define GPIO_PWM_MOT1_MOT2_C1_PORT                                         GPIOA
#define GPIO_PWM_MOT1_MOT2_C1_PIN                                 DL_GPIO_PIN_13
#define GPIO_PWM_MOT1_MOT2_C1_IOMUX                              (IOMUX_PINCM14)
#define GPIO_PWM_MOT1_MOT2_C1_IOMUX_FUNC             IOMUX_PINCM14_PF_TIMG0_CCP1
#define GPIO_PWM_MOT1_MOT2_C1_IDX                            DL_TIMER_CC_1_INDEX

/* Defines for PWM_MOT3_MOT4 */
#define PWM_MOT3_MOT4_INST                                                 TIMG1
#define PWM_MOT3_MOT4_INST_IRQHandler                           TIMG1_IRQHandler
#define PWM_MOT3_MOT4_INST_INT_IRQN                             (TIMG1_INT_IRQn)
#define PWM_MOT3_MOT4_INST_CLK_FREQ                                     32000000
/* GPIO defines for channel 0 */
#define GPIO_PWM_MOT3_MOT4_C0_PORT                                         GPIOA
#define GPIO_PWM_MOT3_MOT4_C0_PIN                                 DL_GPIO_PIN_14
#define GPIO_PWM_MOT3_MOT4_C0_IOMUX                              (IOMUX_PINCM15)
#define GPIO_PWM_MOT3_MOT4_C0_IOMUX_FUNC             IOMUX_PINCM15_PF_TIMG1_CCP0
#define GPIO_PWM_MOT3_MOT4_C0_IDX                            DL_TIMER_CC_0_INDEX
/* GPIO defines for channel 1 */
#define GPIO_PWM_MOT3_MOT4_C1_PORT                                         GPIOA
#define GPIO_PWM_MOT3_MOT4_C1_PIN                                 DL_GPIO_PIN_27
#define GPIO_PWM_MOT3_MOT4_C1_IOMUX                              (IOMUX_PINCM28)
#define GPIO_PWM_MOT3_MOT4_C1_IOMUX_FUNC             IOMUX_PINCM28_PF_TIMG1_CCP1
#define GPIO_PWM_MOT3_MOT4_C1_IDX                            DL_TIMER_CC_1_INDEX

/* Defines for PWM_YuTai */
#define PWM_YuTai_INST                                                     TIMG2
#define PWM_YuTai_INST_IRQHandler                               TIMG2_IRQHandler
#define PWM_YuTai_INST_INT_IRQN                                 (TIMG2_INT_IRQn)
#define PWM_YuTai_INST_CLK_FREQ                                         32000000
/* GPIO defines for channel 0 */
#define GPIO_PWM_YuTai_C0_PORT                                             GPIOA
#define GPIO_PWM_YuTai_C0_PIN                                     DL_GPIO_PIN_21
#define GPIO_PWM_YuTai_C0_IOMUX                                  (IOMUX_PINCM22)
#define GPIO_PWM_YuTai_C0_IOMUX_FUNC                 IOMUX_PINCM22_PF_TIMG2_CCP0
#define GPIO_PWM_YuTai_C0_IDX                                DL_TIMER_CC_0_INDEX
/* GPIO defines for channel 1 */
#define GPIO_PWM_YuTai_C1_PORT                                             GPIOA
#define GPIO_PWM_YuTai_C1_PIN                                      DL_GPIO_PIN_4
#define GPIO_PWM_YuTai_C1_IOMUX                                   (IOMUX_PINCM5)
#define GPIO_PWM_YuTai_C1_IOMUX_FUNC                  IOMUX_PINCM5_PF_TIMG2_CCP1
#define GPIO_PWM_YuTai_C1_IDX                                DL_TIMER_CC_1_INDEX




/* Defines for AHT20 */
#define AHT20_INST                                                          I2C0
#define AHT20_INST_IRQHandler                                    I2C0_IRQHandler
#define AHT20_INST_INT_IRQN                                        I2C0_INT_IRQn
#define AHT20_BUS_SPEED_HZ                                                100000
#define GPIO_AHT20_SDA_PORT                                                GPIOA
#define GPIO_AHT20_SDA_PIN                                         DL_GPIO_PIN_0
#define GPIO_AHT20_IOMUX_SDA                                      (IOMUX_PINCM1)
#define GPIO_AHT20_IOMUX_SDA_FUNC                       IOMUX_PINCM1_PF_I2C0_SDA
#define GPIO_AHT20_SCL_PORT                                                GPIOA
#define GPIO_AHT20_SCL_PIN                                         DL_GPIO_PIN_1
#define GPIO_AHT20_IOMUX_SCL                                      (IOMUX_PINCM2)
#define GPIO_AHT20_IOMUX_SCL_FUNC                       IOMUX_PINCM2_PF_I2C0_SCL

/* Defines for k230_I2C1 */
#define k230_I2C1_INST                                                      I2C1
#define k230_I2C1_INST_IRQHandler                                I2C1_IRQHandler
#define k230_I2C1_INST_INT_IRQN                                    I2C1_INT_IRQn
#define k230_I2C1_TARGET_OWN_ADDR                                           0x10
#define GPIO_k230_I2C1_SDA_PORT                                            GPIOA
#define GPIO_k230_I2C1_SDA_PIN                                    DL_GPIO_PIN_18
#define GPIO_k230_I2C1_IOMUX_SDA                                 (IOMUX_PINCM19)
#define GPIO_k230_I2C1_IOMUX_SDA_FUNC                  IOMUX_PINCM19_PF_I2C1_SDA
#define GPIO_k230_I2C1_SCL_PORT                                            GPIOA
#define GPIO_k230_I2C1_SCL_PIN                                    DL_GPIO_PIN_15
#define GPIO_k230_I2C1_IOMUX_SCL                                 (IOMUX_PINCM16)
#define GPIO_k230_I2C1_IOMUX_SCL_FUNC                  IOMUX_PINCM16_PF_I2C1_SCL


/* Defines for SU_03T */
#define SU_03T_INST                                                        UART1
#define SU_03T_INST_FREQUENCY                                           32000000
#define SU_03T_INST_IRQHandler                                  UART1_IRQHandler
#define SU_03T_INST_INT_IRQN                                      UART1_INT_IRQn
#define GPIO_SU_03T_RX_PORT                                                GPIOA
#define GPIO_SU_03T_TX_PORT                                                GPIOA
#define GPIO_SU_03T_RX_PIN                                        DL_GPIO_PIN_11
#define GPIO_SU_03T_TX_PIN                                        DL_GPIO_PIN_10
#define GPIO_SU_03T_IOMUX_RX                                     (IOMUX_PINCM12)
#define GPIO_SU_03T_IOMUX_TX                                     (IOMUX_PINCM11)
#define GPIO_SU_03T_IOMUX_RX_FUNC                      IOMUX_PINCM12_PF_UART1_RX
#define GPIO_SU_03T_IOMUX_TX_FUNC                      IOMUX_PINCM11_PF_UART1_TX
#define SU_03T_BAUD_RATE                                                (115200)
#define SU_03T_IBRD_32_MHZ_115200_BAUD                                      (17)
#define SU_03T_FBRD_32_MHZ_115200_BAUD                                      (23)
/* Defines for USB_WIFI */
#define USB_WIFI_INST                                                      UART0
#define USB_WIFI_INST_FREQUENCY                                         32000000
#define USB_WIFI_INST_IRQHandler                                UART0_IRQHandler
#define USB_WIFI_INST_INT_IRQN                                    UART0_INT_IRQn
#define GPIO_USB_WIFI_RX_PORT                                              GPIOA
#define GPIO_USB_WIFI_TX_PORT                                              GPIOA
#define GPIO_USB_WIFI_RX_PIN                                      DL_GPIO_PIN_26
#define GPIO_USB_WIFI_TX_PIN                                      DL_GPIO_PIN_25
#define GPIO_USB_WIFI_IOMUX_RX                                   (IOMUX_PINCM27)
#define GPIO_USB_WIFI_IOMUX_TX                                   (IOMUX_PINCM26)
#define GPIO_USB_WIFI_IOMUX_RX_FUNC                    IOMUX_PINCM27_PF_UART0_RX
#define GPIO_USB_WIFI_IOMUX_TX_FUNC                    IOMUX_PINCM26_PF_UART0_TX
#define USB_WIFI_BAUD_RATE                                                (9600)
#define USB_WIFI_IBRD_32_MHZ_9600_BAUD                                     (208)
#define USB_WIFI_FBRD_32_MHZ_9600_BAUD                                      (21)




/* Defines for OLED */
#define OLED_INST                                                          SPI0
#define OLED_INST_IRQHandler                                    SPI0_IRQHandler
#define OLED_INST_INT_IRQN                                        SPI0_INT_IRQn
#define GPIO_OLED_PICO_PORT                                               GPIOA
#define GPIO_OLED_PICO_PIN                                        DL_GPIO_PIN_5
#define GPIO_OLED_IOMUX_PICO                                     (IOMUX_PINCM6)
#define GPIO_OLED_IOMUX_PICO_FUNC                     IOMUX_PINCM6_PF_SPI0_PICO
/* GPIO configuration for OLED */
#define GPIO_OLED_SCLK_PORT                                               GPIOA
#define GPIO_OLED_SCLK_PIN                                        DL_GPIO_PIN_6
#define GPIO_OLED_IOMUX_SCLK                                     (IOMUX_PINCM7)
#define GPIO_OLED_IOMUX_SCLK_FUNC                     IOMUX_PINCM7_PF_SPI0_SCLK
#define GPIO_OLED_CS0_PORT                                                GPIOA
#define GPIO_OLED_CS0_PIN                                         DL_GPIO_PIN_2
#define GPIO_OLED_IOMUX_CS0                                      (IOMUX_PINCM3)
#define GPIO_OLED_IOMUX_CS0_FUNC                       IOMUX_PINCM3_PF_SPI0_CS0



/* Port definition for Pin Group AI_EN */
#define AI_EN_PORT                                                       (GPIOA)

/* Defines for AI_EN01: GPIOA.24 with pinCMx 25 on package pin 28 */
#define AI_EN_AI_EN01_PIN                                       (DL_GPIO_PIN_24)
#define AI_EN_AI_EN01_IOMUX                                      (IOMUX_PINCM25)
/* Port definition for Pin Group OLED_GPIO */
#define OLED_GPIO_PORT                                                   (GPIOA)

/* Defines for OLED_DC: GPIOA.12 with pinCMx 13 on package pin 16 */
#define OLED_GPIO_OLED_DC_PIN                                   (DL_GPIO_PIN_12)
#define OLED_GPIO_OLED_DC_IOMUX                                  (IOMUX_PINCM13)
/* Defines for OLED_RES: GPIOA.3 with pinCMx 4 on package pin 7 */
#define OLED_GPIO_OLED_RES_PIN                                   (DL_GPIO_PIN_3)
#define OLED_GPIO_OLED_RES_IOMUX                                  (IOMUX_PINCM4)


/* clang-format on */

void SYSCFG_DL_init(void);
void SYSCFG_DL_initPower(void);
void SYSCFG_DL_GPIO_init(void);
void SYSCFG_DL_SYSCTL_init(void);
void SYSCFG_DL_PWM_MOT1_MOT2_init(void);
void SYSCFG_DL_PWM_MOT3_MOT4_init(void);
void SYSCFG_DL_PWM_YuTai_init(void);
void SYSCFG_DL_AHT20_init(void);
void SYSCFG_DL_k230_I2C1_init(void);
void SYSCFG_DL_SU_03T_init(void);
void SYSCFG_DL_USB_WIFI_init(void);
void SYSCFG_DL_OLED_init(void);



#ifdef __cplusplus
}
#endif

#endif /* ti_msp_dl_config_h */
