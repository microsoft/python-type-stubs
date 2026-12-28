from numpy import ndarray
from sklearn.utils.validation import check_array, check_X_y


def check_finite_options(X: ndarray, y: ndarray) -> None:
    check_array(X, ensure_all_finite=False)
    check_array(X, ensure_all_finite="allow-nan")
    check_X_y(X, y, ensure_all_finite=True)
    check_X_y(X, y, ensure_all_finite="allow-nan")

    # The supported scikit-learn 1.6 release also accepts the old name.
    check_array(X, force_all_finite=False)
    check_X_y(X, y, force_all_finite=False)
