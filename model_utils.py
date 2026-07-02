import tensorflow as tf
from tensorflow.keras import layers as _layers


# Monkeypatch Dense.from_config to ignore unknown quantization_config in saved models.
# This is more robust across Keras versions than relying solely on custom_objects.
_Dense = _layers.Dense
if not hasattr(_Dense, "_from_config_patched"):
    _orig_from_config = _Dense.from_config

    @classmethod
    def _patched_from_config(cls, config):
        cfg = dict(config)
        cfg.pop("quantization_config", None)
        return _orig_from_config(cfg)

    _layers.Dense.from_config = _patched_from_config
    _layers.Dense._from_config_patched = True


def load_model_with_quantization(model_path, compile=False):
    # Keep a minimal custom_objects mapping as a fallback for edge cases
    return tf.keras.models.load_model(
        model_path,
        compile=compile,
        custom_objects={
            "Dense": _layers.Dense,
        },
    )
