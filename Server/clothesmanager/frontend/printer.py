# -*- coding: utf-8 -*-
"""
Created on Tue Feb  6 13:13:04 2024

@author: Krzysztof Domanski
"""

from escpos.printer import Usb
from escpos.capabilities import Profile
# import usb.backend.libusb1

import time

import os
import math


def setup():
    profile = Profile()
    profile.profile_data["media"]["width"]["pixels"] = 576
    profile.profile_data["media"]["width"]["mm"] = 72
    profile.profile_data["media"]["dpi"] = 203

    # print(make_lines(quote_of_the_day_de))
    p = Usb(0xFFF0, 0x00D2, in_ep=0x81, out_ep=0x02, profile=profile)
    return p

    #print(p.profile.profile_data["media"]["width"]["pixels"])
#exit()
#p = Network(host='192.168.123.123', port=9100)

def enable_line():
    p._raw(bytes([0x13, 0x2B]))
def disable_line():
    p._raw(bytes([0x13, 0x2D]))

def reset_line():
    p._raw(bytes([0x13, 0x43]))
def add_line(x, w=1):
    for x_add in range(w):
        p._raw(bytes([0x13, 0x44, (x+x_add)%256, (x+x_add)//256]))
def fill_line(start, end):
    #for x in range(start, end+1):
    #    add_line(x)
    p._raw(bytes([0x13, 0x4C, start%256, start//256, end%256, end//256]))
def set_line_bits(seq):
    for x, val in enumerate(seq):
        add_line(x)
def line_n_lines(n):
    '''schiebt Papier un n/8 mm weiter'''
    p._raw(bytes([0x13, 0x70, n%256, n//256]))

def feed_back(n):
    while n > 0:
        sub = min(n, 255)
        p._raw(bytes([0x1B, 0x6A, sub]))
        n -= n



def table_lines():
    add_line(0, w=3)
    add_line(4*12, w=2)
    add_line(12*12, w=2)
    add_line(20*12, w=2)
    add_line(28*12, w=2)
    add_line(573, w=3)


def print_test():
    enable_line()
    reset_line()
    fill_line(0, 575)
    line_n_lines(4)

    reset_line()
    table_lines()
    line_n_lines(16)
    #p.set(align="center")
    p.textln(' ID    X       Y        Z')
    fill_line(0, 575)
    line_n_lines(2)
    reset_line()
    table_lines()
    line_n_lines(16)
    import random

    for n in range(3):
        x, y, z = random.random(), random.random(), random.random()
        p.textln(f" {n:2d}  {x:.4f}  {y:.4f}  {y:.4f}")
    fill_line(0, 575)
    line_n_lines(4)
    disable_line()
    #p.qr(URL)
    p.qr("HTTPS://QR.6E9.DE/GB", size=8, center=True, native=False, image_arguments=dict(impl="bitImageColumn"))

    p.cut(feed=False)

        
    # # print(make_lines(quote_of_the_day_en))
    # # for line in make_lines(quote_of_the_day_en):
    # #     print(line)
    # #     p.text(line)

    # p.text(make_lines(quote_of_the_day_en))
    # p.control('LF', count=5)
    # p.cut(feed=False)

    # Send notifications
    # requests.post("https://ntfy.sh/Krzysztof_is_doing_1234", data=quote_of_the_day_en.encode(encoding='utf-8'))
    # requests.post("https://ntfy.sh/Krzysztof_is_doing_1234", data=quote_of_the_day_de.encode(encoding='utf-8'))

def println(p, text):
    p.textln(text)
    time.sleep(0.1)

def print_usage(item, wears):
    p = setup()
    println(p, f"Item: {item.name}")
    time.sleep(0.1)
    println(p, f"Total wears: {len(wears)}")
    try:
        last_wear = wears[-1].datetime
    except IndexError:
        last_wear = "none"
    time.sleep(0.1)
    println(p, f"Last wear: {last_wear}")
    time.sleep(0.1)

    p.cut(feed=False)

