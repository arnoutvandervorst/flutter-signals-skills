import 'package:flutter/widgets.dart';

class ChipRow extends StatelessWidget {
  const ChipRow({super.key});

  @override
  Widget build(BuildContext context) => Wrap(
        spacing: AppSize.space8,
        children: [CustomChip(label: 'a'), CustomChip(label: 'b')],
      );
}
