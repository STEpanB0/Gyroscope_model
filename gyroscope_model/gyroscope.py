from data import GyroscopeInput, GyroscopeOutput


class Gyroscope:

    def calculate(
        self,
        data: GyroscopeInput
    ) -> GyroscopeOutput:

        # Здесь будет математическая модель
        omega_x = data.omega_x + 0.001
        omega_y = data.omega_y + 0.001
        omega_z = data.omega_z + 0.001

        return GyroscopeOutput(
            omega_x=omega_x,
            omega_y=omega_y,
            omega_z=omega_z,
            error_x=0.001,
            error_y=0.001,
            error_z=0.001
        )