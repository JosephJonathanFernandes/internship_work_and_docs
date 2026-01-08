"""
============================================================
AUTOSAR AUTOMOTIVE COMMUNICATION STACK – FULL SIMULATION
CAN | CAN FD | CAN TP | UDS | SECURITY ACCESS | ECU FLASHING
============================================================

Layer Mapping:
Application      -> UDS Tester
DCM              -> UDS Service Handling
PduR             -> PDU Routing
CanTp            -> Segmentation / Reassembly
CanIf            -> CAN / CAN FD abstraction
CAN (MCAL)       -> Arbitration & transmission
============================================================
"""

# ==========================================================
# CAN & CAN FD FRAMES (MCAL LEVEL)
# ==========================================================

class CANFrame:
    def __init__(self, can_id, data):
        self.can_id = can_id
        self.data = data  # max 8 bytes

    def __str__(self):
        return f"CAN  | ID={hex(self.can_id)} | DATA={self.data}"


class CANFDFrame:
    def __init__(self, can_id, data):
        self.can_id = can_id
        self.data = data  # up to 64 bytes

    def __str__(self):
        return f"CAN FD | ID={hex(self.can_id)} | LEN={len(self.data)} | DATA={self.data}"


# ==========================================================
# CAN BUS (Arbitration – MCAL)
# ==========================================================

class CANBus:
    def transmit(self, frames):
        winner = min(frames, key=lambda f: f.can_id)
        print("\n[CAN BUS] Arbitration Result")
        print("Winning Frame ->", winner)
        return winner


# ==========================================================
# CAN IF (AUTOSAR CanIf)
# ==========================================================

class CanIf:
    def send(self, frame):
        print("[CanIf] Sending frame to CAN controller")
        print(frame)


# ==========================================================
# CAN TP (ISO 15765-2)
# ==========================================================

class CanTp:
    def segment(self, payload):
        frames = []

        if len(payload) <= 7:
            frames.append(("SF", payload))
        else:
            frames.append(("FF", payload[:6]))
            remaining = payload[6:]
            seq = 1
            while remaining:
                frames.append((f"CF{seq}", remaining[:7]))
                remaining = remaining[7:]
                seq += 1

        return frames

    def reassemble(self, frames):
        data = b""
        for _, chunk in frames:
            data += chunk
        return data


# ==========================================================
# PDU ROUTER (AUTOSAR PduR)
# ==========================================================

class PduR:
    def route(self, pdu):
        print("[PduR] Routing PDU")
        return pdu


# ==========================================================
# ECU (Server)
# ==========================================================

class ECU:
    def __init__(self):
        self.security_unlocked = False
        self.seed = 0xABCD

    def get_seed(self):
        print("[ECU] Sending Seed")
        return self.seed

    def verify_key(self, key):
        expected_key = self.seed ^ 0xFFFF
        if key == expected_key:
            self.security_unlocked = True
            print("[ECU] Security Access Granted")
            return True
        print("[ECU] Security Access Denied")
        return False

    def flash(self, data):
        if not self.security_unlocked:
            return "Flash Failed: Security Locked"
        return f"Flash Successful ({len(data)} bytes)"


# ==========================================================
# DCM (AUTOSAR Diagnostic Communication Manager)
# ==========================================================

class DCM:
    SECURITY_ACCESS = 0x27
    REQUEST_DOWNLOAD = 0x34
    TRANSFER_DATA = 0x36
    TRANSFER_EXIT = 0x37

    def __init__(self, ecu, cantp, pdur):
        self.ecu = ecu
        self.cantp = cantp
        self.pdur = pdur

    def security_access(self):
        print("\n[DCM] Security Access (0x27)")
        seed = self.ecu.get_seed()
        print(f"[Tester] Seed received: {hex(seed)}")

        key = seed ^ 0xFFFF
        print(f"[Tester] Key calculated: {hex(key)}")

        return self.ecu.verify_key(key)

    def flash_ecu(self, firmware):
        print("\n[DCM] Request Download (0x34)")
        print("[DCM] Transfer Data (0x36)")

        frames = self.cantp.segment(firmware)
        routed = self.pdur.route(frames)

        for f in routed:
            print("CAN TP Frame:", f)

        reassembled = self.cantp.reassemble(routed)

        print("[DCM] Request Transfer Exit (0x37)")
        return self.ecu.flash(reassembled)


# ==========================================================
# MAIN EXECUTION FLOW
# ==========================================================

if __name__ == "__main__":

    print("\n================ CAN ARBITRATION =================")
    can1 = CANFrame(0x300, b"ENGINE")
    can2 = CANFrame(0x120, b"AIRBAG")
    bus = CANBus()
    bus.transmit([can1, can2])

    print("\n================ CAN FD =================")
    fd = CANFDFrame(0x200, bytes(range(32)))
    canif = CanIf()
    canif.send(fd)

    print("\n================ UDS + CAN TP + AUTOSAR =================")
    cantp = CanTp()
    pdur = PduR()
    ecu = ECU()
    dcm = DCM(ecu, cantp, pdur)

    if not dcm.security_access():
        print("Flashing aborted")
        exit()

    firmware = b"FIRMWARE_BINARY_IMAGE_123456789"
    result = dcm.flash_ecu(firmware)

    print("\n[FINAL RESULT]")
    print(result)

    print("\n================ STACK SUMMARY =================")
    print("UDS (DCM) → PduR → CanTp → CanIf → CAN (MCAL)")
