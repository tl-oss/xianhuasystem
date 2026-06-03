document.addEventListener('DOMContentLoaded', function() {
    const deleteButtons = document.querySelectorAll('.confirm-delete');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('确定要删除吗？此操作不可撤销！')) {
                e.preventDefault();
            }
        });
    });

    const cancelButtons = document.querySelectorAll('.confirm-cancel');
    cancelButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('确定要取消此订单吗？')) {
                e.preventDefault();
            }
        });
    });
});

function updateQuantity(cartId, change) {
    const input = document.getElementById('quantity-' + cartId);
    let value = parseInt(input.value) + change;
    if (value < 1) value = 1;
    input.value = value;
    document.getElementById('update-form-' + cartId).submit();
}
