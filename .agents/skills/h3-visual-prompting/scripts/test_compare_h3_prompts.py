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


if __name__ == '__main__':
    unittest.main()
