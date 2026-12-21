# 庐山派 K230 官方人体检测 + I2C0 主机发送检测结果给 MSPM0G3507
# K230: GPIO48=SCL(IIC0_SCL), GPIO49=SDA(IIC0_SDA)
# MSPM0: I2C1, PA15=SCL(封装脚19), PA18=SDA(封装脚22)；地址=0x10
# 帧格式：A5, found, center_x(0..100), confidence(0..100), checksum
# checksum 为前4字节异或；center_x=50 表示画面中心。

from machine import FPIOA, I2C
from libs.PipeLine import PipeLine, ScopedTiming
from libs.AIBase import AIBase
from libs.AI2D import Ai2d
import nncase_runtime as nn
import ulab.numpy as np
import aicube
import os
import sys
import time
import gc


# -------------------- 按实际硬件修改 --------------------
I2C_ID = 0
I2C_SCL_GPIO = 48
I2C_SDA_GPIO = 49
MSPM0_I2C_ADDR = 0x10
I2C_FREQ = 100000

DISPLAY_MODE = "lcd"       # 官方例程："lcd" 或 "hdmi"
RGB888P_SIZE = [1920, 1080]
DISPLAY_SIZE = [800, 480]   # lcd=800x480；hdmi=1920x1080
KMODEL_PATH = "/sdcard/examples/kmodel/person_detect_yolov5n.kmodel"
MODEL_INPUT_SIZE = [640, 640]
CONFIDENCE_THRESHOLD = 0.2
NMS_THRESHOLD = 0.6
LABELS = ["person"]
ANCHORS = [10, 13, 16, 30, 33, 23, 30, 61, 62, 45, 59, 119,
           116, 90, 156, 198, 373, 326]
SEND_INTERVAL_MS = 50


def align_up(value, alignment):
    return ((value + alignment - 1) // alignment) * alignment

class PersonDetectionApp(AIBase):
    """沿用官方 person_detection.py 的预处理、后处理和绘制流程。"""

    def __init__(self, kmodel_path, model_input_size, labels, anchors,
                 confidence_threshold=0.2, nms_threshold=0.5,
                 nms_option=False, strides=(8, 16, 32),
                 rgb888p_size=(224, 224), display_size=(1920, 1080),
                 debug_mode=0):
        super().__init__(kmodel_path, model_input_size, rgb888p_size, debug_mode)
        self.model_input_size = model_input_size
        self.labels = labels
        self.anchors = anchors
        self.strides = list(strides)
        self.confidence_threshold = confidence_threshold
        self.nms_threshold = nms_threshold
        self.nms_option = nms_option
        self.rgb888p_size = [align_up(rgb888p_size[0], 16), rgb888p_size[1]]
        self.display_size = [align_up(display_size[0], 16), display_size[1]]
        self.debug_mode = debug_mode
        self.ai2d = Ai2d(debug_mode)
        self.ai2d.set_ai2d_dtype(nn.ai2d_format.NCHW_FMT,
                                 nn.ai2d_format.NCHW_FMT,
                                 np.uint8, np.uint8)

    def config_preprocess(self, input_image_size=None):
        with ScopedTiming("set preprocess config", self.debug_mode > 0):
            ai2d_input_size = input_image_size or self.rgb888p_size
            top, bottom, left, right = self.get_padding_param()
            self.ai2d.pad([0, 0, 0, 0, top, bottom, left, right], 0, [0, 0, 0])
            self.ai2d.resize(nn.interp_method.tf_bilinear,
                             nn.interp_mode.half_pixel)
            self.ai2d.build(
                [1, 3, ai2d_input_size[1], ai2d_input_size[0]],
                [1, 3, self.model_input_size[1], self.model_input_size[0]])

    def postprocess(self, results):
        with ScopedTiming("postprocess", self.debug_mode > 0):
            return aicube.anchorbasedet_post_process(
                results[0], results[1], results[2], self.model_input_size,
                self.rgb888p_size, self.strides, len(self.labels),
                self.confidence_threshold, self.nms_threshold,
                self.anchors, self.nms_option)

    def draw_result(self, pipeline, detections):
        with ScopedTiming("display_draw", self.debug_mode > 0):
            pipeline.osd_img.clear()
            if not detections:
                return
            for det in detections:
                x1, y1, x2, y2 = det[2], det[3], det[4], det[5]
                width = float(x2 - x1) * self.display_size[0] // self.rgb888p_size[0]
                height = float(y2 - y1) * self.display_size[1] // self.rgb888p_size[1]
                x1 = int(x1 * self.display_size[0] // self.rgb888p_size[0])
                y1 = int(y1 * self.display_size[1] // self.rgb888p_size[1])
                x2 = int(x2 * self.display_size[0] // self.rgb888p_size[0])
                y2 = int(y2 * self.display_size[1] // self.rgb888p_size[1])
                if height < 0.1 * self.display_size[0]:
                    continue
                if width < 0.25 * self.display_size[0] and (
                        x1 < 0.03 * self.display_size[0] or
                        x2 > 0.97 * self.display_size[0]):
                    continue
                if width < 0.15 * self.display_size[0] and (
                        x1 < 0.01 * self.display_size[0] or
                        x2 > 0.99 * self.display_size[0]):
                    continue
                pipeline.osd_img.draw_rectangle(
                    x1, y1, int(width), int(height),
                    color=(255, 0, 255, 0), thickness=2)
                pipeline.osd_img.draw_string_advanced(
                    x1, max(0, y1 - 50), 32,
                    " " + self.labels[det[0]] + " " + str(round(det[1], 2)),
                    color=(255, 0, 255, 0))

    def get_padding_param(self):
        dst_w, dst_h = self.model_input_size
        input_w, input_h = self.rgb888p_size
        ratio = min(dst_w / input_w, dst_h / input_h)
        new_w, new_h = int(ratio * input_w), int(ratio * input_h)
        dw, dh = (dst_w - new_w) / 2, (dst_h - new_h) / 2
        top = int(round(dh - 0.1))
        bottom = int(round(dh + 0.1))
        left = int(round(dw - 0.1))
        right = int(round(dw - 0.1))
        return top, bottom, left, right


def make_frame(found, center_x, confidence):
    packet = bytearray((0xA5, found, center_x, confidence, 0))
    packet[4] = packet[0] ^ packet[1] ^ packet[2] ^ packet[3]
    return packet


def choose_person(detections, image_width):
    # 多人时选置信度最高的人。
    best = None
    for det in detections:
        if best is None or det[1] > best[1]:
            best = det
    if best is None:
        return 0, 0, 0
    center_x = (float(best[2]) + float(best[4])) * 0.5
    x_percent = int(max(0, min(100, center_x * 100.0 / image_width)))
    confidence = int(max(0, min(100, float(best[1]) * 100)))
    return 1, x_percent, confidence


def main():
    # K230 I2C0 的 FPIOA 映射：GPIO48=SCL、GPIO49=SDA。
    # 对端 MSPM0 使用自己的 I2C1。总线号无需相同。
    fpioa = FPIOA()
    fpioa.set_function(I2C_SCL_GPIO, FPIOA.IIC0_SCL, pu=1)
    fpioa.set_function(I2C_SDA_GPIO, FPIOA.IIC0_SDA, pu=1)
    i2c = I2C(I2C_ID, scl=I2C_SCL_GPIO, sda=I2C_SDA_GPIO, freq=I2C_FREQ)
    print("I2C scan:", [hex(addr) for addr in i2c.scan()])

    pipeline = PipeLine(rgb888p_size=RGB888P_SIZE,
                        display_size=DISPLAY_SIZE,
                        display_mode=DISPLAY_MODE)
    detector = None
    try:
        pipeline.create()
        actual_display_size = pipeline.get_display_size()
        detector = PersonDetectionApp(
            KMODEL_PATH, MODEL_INPUT_SIZE, LABELS, ANCHORS,
            confidence_threshold=CONFIDENCE_THRESHOLD,
            nms_threshold=NMS_THRESHOLD, nms_option=False,
            strides=[8, 16, 32], rgb888p_size=RGB888P_SIZE,
            display_size=actual_display_size, debug_mode=0)
        detector.config_preprocess()

        last_send = time.ticks_ms()
        last_packet_ms = last_send
        last_state = None
        while True:
            os.exitpoint()
            with ScopedTiming("total", 1):
                image_frame = pipeline.get_frame()
                detections = detector.run(image_frame)
                detector.draw_result(pipeline, detections)
                pipeline.show_image()

                now = time.ticks_ms()
                if time.ticks_diff(now, last_send) >= SEND_INTERVAL_MS:
                    found, x_percent, confidence = choose_person(
                        detections, detector.rgb888p_size[0])
                    state = (found, x_percent, confidence)
                    if (state != last_state or
                            time.ticks_diff(now, last_packet_ms) >= 500):
                        packet = make_frame(found, x_percent, confidence)
                        try:
                            i2c.writeto(MSPM0_I2C_ADDR, packet)
                            last_state = state
                            last_packet_ms = now
                            print("I2C TX:", list(packet))
                        except OSError as exc:
                            print("I2C write failed:", exc)
                    last_send = now
                gc.collect()
    except Exception as exc:
        sys.print_exception(exc)
    finally:
        if detector is not None:
            detector.deinit()
        pipeline.destroy()


if __name__ == "__main__":
    main()
