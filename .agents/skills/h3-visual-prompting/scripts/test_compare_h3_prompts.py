"""Offline regression tests; no ComfyUI or media generation."""
import unittest
from compare_h3_prompts import load_prompt, compare

T = ('integrated_multimodal_description: [Shot 1] A woman walks barefoot. '
     '[Shot 2] At 00:04.000, she stops. '
     '(S1) She says <d>[Chinese] 到了。</d>\n'
     'overall_soundscape: Footsteps.\nnon_diegetic_music: N/A')
R = ('subject_definitions:\n<Subject 1> is the woman in <Picture 1>.\n'
     'summary:\n[reference generation] The woman stands.\n'
     'retention_analysis:\n<Subject 1>: fully_preserved - appearance.\n'
     'detailed_description:\nSoft daylight. [Shot 1] <Subject 1> stands.\n'
     'overall_soundscape:\nQuiet room.\nnon_diegetic_music:\nN/A')


def wrap(body, slots='[]', label='Video_001'):
    return ('[SHOT_START]\n### ' + label + '\n**时长**: 10 秒\n===H3_PROMPT===\n' + body
            + '\n===SCENE_INSTRUCTION===\n{"slots":' + slots + '}'
            + '\n===VIDEO_INSTRUCTION===\n{"slots":[]}'
            + '\n===AUDIO_INSTRUCTION===\n{"slots":[]}\n[SHOT_END]')


def report(a, b, mode='t2va', **kwargs):
    return compare(load_prompt(a, mode, 10), load_prompt(b, mode, 10), mode, **kwargs)


class RevisionTests(unittest.TestCase):
    def test_audio_only(self):
        r = report(T, T.replace('Footsteps.', 'Soft barefoot footfalls.'),
                   allow_shots=[], allow_fields=['overall_soundscape'])
        self.assertEqual(r['status'], 'text_checks_passed')
        self.assertEqual(r['changed_fields'], ['overall_soundscape'])
        self.assertEqual(r['changed_shots'], [])
        self.assertNotEqual(r['before']['body_sha256'], r['after']['body_sha256'])

    def test_outside_scope(self):
        r = report(T, T.replace('she stops', 'she jumps'), allow_shots=[1])
        self.assertIn('Shot 2 changed outside scope', r['violations'])
        self.assertEqual(r['changed_shots'], [2])

    def test_cut_lock(self):
        b = T.replace('00:04.000', '00:05.000')
        self.assertIn('cut_sequence_changed', report(T, b)['violations'])
        self.assertFalse(report(T, b, allow_cuts=True)['violations'])

    def test_dialogue_lock(self):
        self.assertIn('dialogue_payload_changed', report(T, T.replace('到了。', '你好。'))['violations'])

    def test_music_lock_with_scope(self):
        self.assertIn('Field non_diegetic_music changed outside scope',
                      report(T, T.replace('N/A', 'Piano.'), allow_shots=[])['violations'])

    def test_ref_prefix_and_reference_locks(self):
        b = R.replace('Soft daylight', 'Moonlight').replace('<Picture 1>', '<Picture 2>')
        r = report(R, b, 'ref2va', allow_shots=[1])
        self.assertIn('Description prefix changed outside scope', r['violations'])
        self.assertIn('reference_occurrences_changed', r['violations'])

    def test_wrapped_slots_and_metadata(self):
        r = report(wrap(R, '["角色:甲"]'), wrap(R, '["角色:乙"]', 'Video_002'), 'ref2va')
        self.assertIn('slots_changed', r['violations'])
        self.assertIn('metadata_changed', r['violations'])
        self.assertEqual(r['before']['body_sha256'], r['after']['body_sha256'])

    def test_unchanged_wrapper(self):
        r = report(wrap(T), wrap(T), allow_shots=[])
        self.assertFalse(r['violations'])
        self.assertEqual(r['before'], r['after'])
        self.assertEqual(r['semantic_and_media_validation'], 'not_performed')

    def test_invalid_inputs(self):
        for prompt in (wrap(T) + '\n' + wrap(T), T.replace('00:04.000', '00:10.000')):
            with self.subTest(prompt=prompt), self.assertRaises(ValueError):
                load_prompt(prompt, 't2va', 10)


    def test_speaker_marker_change_and_allowance(self):
        b = T.replace('(S1)', '(S2)')
        r = report(T, b)
        self.assertIn('speaker_markers_changed', r['violations'])
        self.assertFalse(r['flags']['dialogue_payload_changed'])
        r = report(T, b, allow_dialogue=True, allow_shots=[2])
        self.assertFalse(r['violations'])
        self.assertTrue(r['manual_review_required'])
        self.assertIn('Shot 2 changed outside scope', report(T, b, allow_dialogue=True, allow_shots=[1])['violations'])

    def test_dialogue_moved_between_shots(self):
        b = T.replace(' (S1) She says <d>[Chinese] 到了。</d>', '').replace(
            '[Shot 2]', '(S1) She says <d>[Chinese] 到了。</d> [Shot 2]')
        self.assertIn('dialogue_locations_changed', report(T, b)['violations'])
        self.assertFalse(report(T, b, allow_dialogue=True)['violations'])

    def test_group_marker_order_and_membership(self):
        a = T.replace('(S1)', '(S1,S2)')
        self.assertFalse(report(a, a.replace('(S1,S2)', '(S2, S1)'))['violations'])
        self.assertIn('speaker_markers_changed', report(a, a.replace('(S1,S2)', '(S1,S3)'))['violations'])

    def test_unresolved_marker_is_review_not_identity_guess(self):
        for replacement in ('', '(S1) faces (S2).', '(S1) faces (S2) and'):
            with self.subTest(replacement=replacement):
                r = report(T, T.replace('(S1)', replacement))
                self.assertFalse(r['violations'])
                self.assertTrue(r['manual_review_required'])
                self.assertIn('dialogue_marker_unresolved', r['manual_review'][0]['reasons'])

    def test_markers_do_not_inherit_from_prior_dialogue_or_shot(self):
        a = T.replace('[Shot 2]', '(S9) He says <d>[Chinese] (S8) 好。</d> [Shot 2]').replace(
            '(S1) She says', 'She says').replace('到了。</d>', '到了。</d> She adds <d>[Chinese] 好。</d>')
        markers = [d['marker'] for d in report(a, a)['before']['bindings']['dialogue']]
        self.assertEqual(markers, [['S9'], None, None])

    def test_subject_picture_swap_same_counts(self):
        a = R.replace('summary:', '<Subject 2> is the man in <Picture 2>.\nsummary:')
        b = a.replace('<Picture 1>', '<Picture 9>').replace('<Picture 2>', '<Picture 1>').replace('<Picture 9>', '<Picture 2>')
        r = report(a, b, 'ref2va')
        self.assertFalse(r['flags']['reference_occurrences_changed'])
        self.assertIn('subject_reference_bindings_changed', r['violations'])
        self.assertFalse(report(a, b, 'ref2va', allow_references=True)['violations'])
        self.assertIn('Field subject_definitions changed outside scope', report(a, b, 'ref2va', allow_references=True, allow_shots=[])['violations'])

    def test_reference_moved_across_fields_and_shots(self):
        a = R.replace('Soft daylight.', 'Soft daylight from <Video 1>.').replace('stands.\noverall_soundscape:', 'stands. [Shot 2] At 00:04.000, she sits.\noverall_soundscape:')
        for b in (a.replace(' from <Video 1>', '').replace('Quiet room.', 'Quiet room in <Video 1>.'),
                  a.replace(' from <Video 1>', '').replace('she sits.', 'she sits in <Video 1>.')):
            with self.subTest(b=b):
                r = report(a, b, 'ref2va')
                self.assertFalse(r['flags']['reference_occurrences_changed'])
                self.assertIn('reference_locations_changed', r['violations'])

    def test_same_source_different_prose_requires_review(self):
        r = report(R, R.replace('is the woman in', 'takes her pose from'), 'ref2va')
        self.assertFalse(r['violations'])
        self.assertTrue(r['manual_review_required'])
        self.assertIn('reference_context_changed', r['manual_review'][0]['reasons'])

    def test_multiline_subject_does_not_guess_binding(self):
        r = report(R, R.replace('is the woman in <Picture 1>.', 'is the woman.\nAppearance from <Picture 1>.'), 'ref2va')
        self.assertFalse(r['violations'])
        self.assertIn('subject_reference_coverage_changed', r['manual_review'][0]['reasons'])

    def test_unrelated_audio_edit_needs_no_binding_review(self):
        r = report(T, T.replace('Footsteps.', 'Soft steps.'))
        self.assertFalse(r['manual_review_required'])
        self.assertEqual(r['manual_review'], [])
        self.assertEqual(r['semantic_and_media_validation'], 'not_performed')

    def test_same_marker_different_speaker_prose_requires_review(self):
        r = report(T, T.replace('She says', 'He says'))
        self.assertFalse(r['violations'])
        self.assertTrue(r['manual_review_required'])
        self.assertIn('dialogue_context_changed', r['manual_review'][0]['reasons'])

    def test_keyframe_mode_comparison_and_header_lock(self):
        fl_a = (
            'How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the '
            '0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 8.00-second mark of the target video.\n\n'
            'integrated_multimodal_description: [Shot 1] Starting from Picture 1, she lifts the umbrella and settles into Picture 2.\n'
            'overall_soundscape: Rain on pavement.\n'
            'non_diegetic_music: N/A'
        )
        fl_b = fl_a.replace('lifts the umbrella', 'lifts the umbrella with a metallic click')
        res = compare(load_prompt(fl_a, 'fl2va', 8), load_prompt(fl_b, 'fl2va', 8), 'fl2va', allow_shots=[1])
        self.assertEqual(res['status'], 'text_checks_passed')

        fl_two_shots = fl_a.replace('Shot 1) aligns with the 8.00', 'Shot 2) aligns with the 8.00').replace(
            'and settles into Picture 2.', '[Shot 2] At 00:04.000, she settles into Picture 2.'
        )
        locked = compare(load_prompt(fl_a, 'fl2va', 8), load_prompt(fl_two_shots, 'fl2va', 8), 'fl2va', allow_cuts=True)
        self.assertIn('header_changed', locked['violations'])
        unlocked = compare(load_prompt(fl_a, 'fl2va', 8), load_prompt(fl_two_shots, 'fl2va', 8),
                           'fl2va', allow_cuts=True, allow_header=True)
        self.assertEqual(unlocked['status'], 'text_checks_passed')

    def test_wrapped_1160_slot_mismatch_rejected(self):
        bad_wrapped = wrap(R.replace('<Picture 1>', '<Picture 2>'), '["角色:甲"]')
        with self.assertRaisesRegex(ValueError, '<Picture 2> exceeds SCENE_INSTRUCTION slot count'):
            load_prompt(bad_wrapped, 'ref2va', 10)

    def test_wrapped_1160_enforces_declared_duration_when_none(self):
        late = wrap(T.replace('00:04.000', '00:10.500'))
        with self.assertRaisesRegex(ValueError, 'Cut times must increase and stay within the video duration'):
            load_prompt(late, 't2va', None)


if __name__ == '__main__':
    unittest.main()
