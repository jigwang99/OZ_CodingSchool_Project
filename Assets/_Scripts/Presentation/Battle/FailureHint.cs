using System;
using AutoBattler.Audio;
using AutoBattler.Managers;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace AutoBattler.Presentation.Battle
{
    /// <summary>비활성 버튼 클릭 시 실패 사유를 토스트로 전달.</summary>
    public sealed class FailureHint : MonoBehaviour, IPointerDownHandler, IPointerClickHandler
    {
        [SerializeField] private Button button;
        private Func<string> reason;
        private Func<bool> allowed;
        private Action<string> notify;
        private string pressedReason;
        private int pressedPointerId;

        public void Bind(Func<string> failure, Func<bool> canReport, Action<string> publish)
        { pressedReason = null; reason = failure; allowed = canReport; notify = publish; }

        public void OnPointerDown(PointerEventData eventData)
        {
            pressedReason = null;
            if (eventData.button != PointerEventData.InputButton.Left || eventData.dragging
                || !button.IsActive() || button.IsInteractable() || allowed?.Invoke() != true) return;
            // 구매 성공으로 같은 클릭 안에서 비활성화된 버튼은 안내 대상에서 제외.
            pressedPointerId = eventData.pointerId;
            pressedReason = reason?.Invoke();
        }

        public void OnPointerClick(PointerEventData eventData)
        {
            string message = pressedReason;
            pressedReason = null;
            if (eventData.button != PointerEventData.InputButton.Left || eventData.dragging
                || eventData.pointerId != pressedPointerId || !button.IsActive()
                || button.IsInteractable() || allowed?.Invoke() != true) return;
            if (string.IsNullOrEmpty(message)) return;
            notify?.Invoke(message);
            SoundManager.PlayEffect(SoundId.Denied);
        }

        private void OnDisable() => pressedReason = null;
    }
}
