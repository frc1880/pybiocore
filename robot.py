from typing import override

import magicbot
import telemetry
from wpilib import Field2d, RobotController, Timer, XboxController

from components.chassis import ChassisComponent
from swerves.potatobot import tuner_constants as potato_tuner_constants


class Jackie(magicbot.MagicRobot):
    chassis: ChassisComponent

    @override
    def create_objects(self) -> None:
        self.gamepad = XboxController(0)

        self.field = Field2d()

        if RobotController.get_serial_number() == "0xdeadbeef":
            self.chassis_tuner_constants = potato_tuner_constants
        else:
            self.chassis_tuner_constants = potato_tuner_constants

        self.sim_loop_timer = Timer()
        self.sim_loop_timer.start()

    @override
    def robot_periodic(self) -> None:
        telemetry.log("Field", self.field)

    @override
    def disabled_init(self) -> None:
        pass

    @override
    def disabled_periodic(self) -> None:
        pass

    @override
    def teleop_init(self) -> None:
        pass

    @override
    def teleop_periodic(self) -> None:
        pass

    @override
    def simulation_init(self) -> None:
        self.sim_loop_timer.reset()

    @override
    def simulation_periodic(self) -> None:
        tm_diff = self.sim_loop_timer.get()
        self.sim_loop_timer.reset()

        self.chassis.sim_periodic(tm_diff)
