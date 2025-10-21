"""Primitives for operating on Pinterest pins"""
import logging
import json
from friendlypins.thumbnail import Thumbnail


class Pin(object):
    """Abstraction around a Pinterest pin

    :param dict data: Raw Pinterest API data describing a pin
    :param rest_io: reference to the Pinterest REST API
    :type rest_io: :class:`friendlypins.utils.rest_io.RestIO`
    """

    def __init__(self, data, rest_io):
        """TODO: Implement this function"""
        self._data = data
        self._io = rest_io

    def __str__(self):
        """String representation of this pin, for debugging purposes

        :rtype: :class:`str`
        """
        return "Pin: {0}".format(self.note or "No description")

    def __repr__(self):
        """Pin representation in string format

        :rtype: :class:`str`
        """
        return "Pin(id={0}, note='{1}')".format(self.unique_id, self.note or "")

    @property
    def url(self):
        """Web address for the UI associated with the pin

        :rtype: :class:`str`
        """
        return self._data.get('url')

    @property
    def note(self):
        """Descriptive text associated with pin

        :rtype: :class:`str`
        """
        return self._data.get('note')

    @property
    def link(self):
        """Source URL containing the original data for the pin

        :rtype: :class:`str`
        """
        return self._data.get('link')

    @property
    def unique_id(self):
        """The unique identifier associated with this pin

        :rtype: :class:`int`
        """
        pin_id = self._data.get('id')
        return int(pin_id) if pin_id is not None else None

    @property
    def media_type(self):
        """Gets descriptor for the type of data stored in the pin's link

        Returns None if the type of data associated with the Pin
        is unknown

        :rtype: :class:`str`
        """
        return self._data.get('media_type')

    @property
    def thumbnail(self):
        """Gets the thumbnail image associated with this pin

        :rtype: :class:`friendlypins.thumbnail.Thumbnail`
        """
        image_data = self._data.get('image')
        if image_data:
            return Thumbnail(image_data)
        return None

    def delete(self):
        """Removes this pin from it's respective board"""
        self._io.delete('pins/{0}'.format(self.unique_id))


if __name__ == "__main__":
    pass
